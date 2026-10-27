(async () => {
  const w = (ms) => new Promise((r) => setTimeout(r, ms)); const q = (s) => document.querySelector(s), qa = (s) => [...document.querySelectorAll(s)];
  const out = []; const errs = []; window.addEventListener('error', (e) => errs.push(e.message)); window.ictlFast = true; localStorage.clear();
  if (window.PLAY_SUBJECT) ictl.setSubject(ictl.SUBJECTS[window.PLAY_SUBJECT]);
  ictl.courseMenu(); await w(600); qa('.node:not(.locked)')[window.PLAY_STRAND || 0].click(); await w(600); qa('.node:not(.locked)')[window.PLAY_MOD || 0].click(); for (let t = 0; t < 50 && !ictl.ctx.mod; t++) await w(100); await w(500);
  const mod = ictl.ctx.mod; if (!mod) throw new Error('module did not load'); const next = async () => { q('#next').click(); await w(150); }; const log = (n, r) => out.push([n, r]);
  async function lesson(item) {
    const pages = item.pages; if (item === ictl.ctx.mod.topics.find((t) => t.items.includes(item)).items[0] && pages[0].type !== 'title') throw new Error('first lesson of a topic has no title card');
    for (let i = 0; i < pages.length; i++) {
      const p = pages[i];
      if (p.type === 'scene') { if (!q('.poster')) throw new Error('no poster on first scene'); await next(); /* start */ for (let k = 1; k < p.lines.length; k++) await next(); }
      if (p.type === 'cards') { qa('.flip, .cb-card').forEach((f) => f.click()); await w(100); if (!/Discovered \d+ \/ \d+/.test(q('.discovered').textContent)) throw new Error('no counter'); }
      if (p.type === 'match') for (const c of qa('.cols > div:first-child .chip')) { c.click(); const pr = p.pairs.find((x) => x[0] === c.textContent); qa('.cols > div:last-child .chip').find((x) => x.textContent === pr[1]).click(); }
      if (p.type === 'order') for (const it of p.items) qa('.panel .chip').find((x) => x.textContent === it && !x.classList.contains('done')).click();
      if (p.type === 'hotspot') qa('.hot').forEach((h) => h.click());
      if (p.type === 'explore') { const hs = qa('.xhot'); if (hs.length !== p.parts.length) throw new Error('explore hotspot count mismatch'); for (const h of hs) { h.click(); for (let z = 0; z < 25 && !q('.xline'); z++) await w(100); if (!q('.xline')) throw new Error('no arrow drawn'); if (!q('.xtext').textContent.length) throw new Error('no text'); } await w(200); }
      if (p.type === 'drawsteps') { for (let k = 0; k < 8; k++) { q('.vb-next').click(); await w(150); } if (!q('.dsall')) throw new Error('drawsteps did not finish'); if (q('.dsall li') === null) throw new Error('no step list'); }
      if (p.type === 'oblique') { q('button[data-k="proj"][data-v="cavalier"]').click(); q('button[data-k="angle"][data-v="30"]').click(); await w(100); if (!q('.oblsvg')) throw new Error('no drawing'); }
      if (p.type === 'locate') { for (let ri = 0; ri < p.rounds.length; ri++) { const rd = p.rounds[ri], svg = q('.loc'), L = rd.proj === 'cabinet' ? rd.d / 2 : rd.d, an = (rd.angle * Math.PI) / 180, m = svg.getScreenCTM();
          const clickAt = (tx, ty) => svg.dispatchEvent(new MouseEvent('click', { clientX: m.a * tx + m.c * ty + m.e, clientY: m.b * tx + m.d * ty + m.f, bubbles: true }));
          if (ri === 1) { clickAt(20, 20); await w(80); clickAt(25, 25); await w(120); } else { clickAt(90 + rd.w + L * Math.cos(an), 190 - L * Math.sin(an)); await w(120); }
          const nb = q('.panel .btn'); if (!nb || nb.style.display === 'none') throw new Error('round did not finish'); if (ri < p.rounds.length - 1) { nb.click(); await w(150); } } }
      if (p.type === 'blocks') { const B = window.__blk; if (!B) throw new Error('no block api');
        B.load([]); await w(50); B.add('move'); if (B.count() !== 1) throw new Error('clicking a palette block did not add it'); B.load(p.check.kind === 'trials' ? [] : [{ t: 'move', v: { n: 5 } }]); await w(50);
        if (p.check.kind === 'trials') { const r0 = await B.check(); if (r0 && r0.ok) throw new Error('empty app should fail'); } else { await B.run(); if (B.solved) throw new Error('wrong program was accepted'); }
        B.load(p.solution); await w(80); if (p.check.kind === 'trials') { const r = await B.check(); if (!r.ok) throw new Error('solution failed: ' + r.msg); } else { await B.run(); await w(100); if (!B.solved) throw new Error('solution not accepted: ' + B.msg()); } }
      if (p.type === 'budget') { const B = window.__budget; if (!B) throw new Error('no budget api'); const cost = p.items.reduce((s, i) => s + i.price * (p.needs[i.id] || 0), 0);
        B.set({}); B.price(1); if (B.solved) throw new Error('empty bill accepted'); B.set(p.needs); B.price(cost); if (B.solved) throw new Error('price without profit accepted'); B.price(Math.round(cost * (1 + p.profit / 100))); await w(80); if (!B.solved) throw new Error('budget not accepted: ' + B.msg()); }
      if (p.type === 'template') { const T = window.__tpl; if (!T) throw new Error('no template api'); T.check(); if (T.solved) throw new Error('empty plan accepted'); p.sections.forEach((sec, i) => T.pick(i, (sec.answer + 1) % sec.options.length)); T.check(); if (T.solved) throw new Error('wrong plan accepted'); p.sections.forEach((sec, i) => T.pick(i, sec.answer)); T.check(); await w(80); if (!T.solved) throw new Error('plan not accepted: ' + T.msg()); }
      if (p.type === 'action') { for (let k = 0; k < p.steps.length; k++) { window.__action.step(); await w(150 + 5200); if (k < p.steps.length - 1 && window.__action.done()) throw new Error('done too early'); } if (!window.__action.done()) throw new Error('action steps did not finish'); }
      if (p.type === 'hub') { const H = window.__hub; if (!H) throw new Error('no hub api'); H.click(); for (let z = 0; z < 60 && !H.done; z++) await w(100); if (!H.done) throw new Error('hub did not finish'); }
      if (p.type === 'story') { await w(300); await next(); for (let z = 0; z < 30 && !q('.fsn-bar.ready'); z++) await w(100); if (!q('.fsn-bar.ready')) throw new Error('story did not finish'); }
      if (p.type === 'sim') { const S = window.__sim; if (!S) throw new Error('no sim api'); for (let z = 0; z < S.steps; z++) { S.step(); await w(120); } if (!S.done) throw new Error('sim did not finish'); }
      if (p.type === 'fgame') { const G = window.__fgame; G.run(); for (let z = 0; z < 200 && !G.done; z++) await w(100); if (!G.done) throw new Error('fgame did not finish'); }
      if (p.type === 'puppet') { const P = window.__puppet; if (!P) throw new Error('no puppet api'); await P.run(); for (let z = 0; z < 50 && !P.done; z++) await w(100); if (!P.done) throw new Error('puppet did not finish'); }
      if (p.type === 'profile') { const it = qa('.interest'); it[0].click(); it[3].click(); await w(60); if (!qa('.career').length) throw new Error('profile shows no careers'); }
      if (p.type === 'scenario') { const ch = qa('.panel .opt'), wrongI = p.choices.findIndex((c) => !c.ok), okI = p.choices.findIndex((c) => c.ok); ch[wrongI].click(); await w(40); if (!/fb bad/.test(q('.panel .fb').className)) throw new Error('no bad feedback'); ch[okI].click(); await w(40); if (!/fb good/.test(q('.panel .fb').className)) throw new Error('no good feedback'); }
      if (p.type === 'sort') { for (const it of p.items) { const chip = qa('.sitem').find((c) => c.textContent.trim() === it.label && !c.classList.contains('done')); chip.dispatchEvent(new PointerEvent('pointerdown', { clientX: 5, clientY: 5, bubbles: true })); window.dispatchEvent(new PointerEvent('pointerup', { clientX: 5, clientY: 5, bubbles: true })); await w(30); qa('.bin').find((bn) => bn.dataset.k === it.bin).click(); await w(30); } }
      if (['npad', 'reveal', 'showme', 'compare', 'opener'].includes(p.type)) { const K = window.__kit; if (!K || K.kind !== p.type) throw new Error('no kit api on ' + p.type);   // stepped kit pages: Next steps inside the page, Back steps back
        for (let s = 1; s < K.steps; s++) { await next(); if (K.k !== s) throw new Error(p.type + ' did not step to ' + s); }
        if (K.steps > 1) { q('#back').click(); await w(100); if (K.k !== K.steps - 2) throw new Error(p.type + ' Back did not step back'); await next(); } }
      if (p.type === 'explorer') { const K = window.__kit; const n = (p.points || p.items).length; if (K.done) throw new Error('explorer done before clicking'); for (let i = 0; i < n; i++) { K.open(i); await w(40); } if (!K.done) throw new Error('explorer not done after all items'); }
      if (p.type === 'tryit') { const K = window.__kit; for (let s = 0; s < p.steps.length; s++) { K.play(); await w(120); } if (!K.done) throw new Error('tryit did not finish'); }
      if (p.type === 'board') { const Bd = window.__board; if (!Bd) throw new Error('no board api'); for (let z = 0; z < 200 && !Bd.done; z++) await w(100); if (!Bd.done) throw new Error('board lesson did not finish: ' + p.title + ' k=' + Bd.k + ' of ' + Bd.steps + ' t=' + Bd.t); }
      if (p.type === 'solve') { const S = window.__solve; if (!S) throw new Error('no solve api'); S.run(); for (let z = 0; z < 300 && !S.done; z++) await w(100); if (!S.done) throw new Error('solve page did not finish'); }
      if (p.type === 'activity') { const K = window.__kit; if (!q('#next').disabled) throw new Error('activity open before ticking'); K.tickAll(); await w(80); }
      await w(80); if (q('#next').disabled) throw new Error('locked after activity on ' + p.type);
      if (p.type === 'notes' || p.type === 'title') { await next(); if (p.type === 'notes' && !q('.psummary') && !q('.welcome .fsn-bar.ready')) throw new Error('first Next did not show all the points on notes'); if (p.type === 'title' && q('.tbox .w:not(.on)')) throw new Error('first Next did not finish the title text'); }  // first Next completes the animated text
      await next();
    }
  }
  const pointerDrag = async (chip, slot) => { const c = chip.getBoundingClientRect(), s = slot.getBoundingClientRect(); const ev = (t, x, y) => new PointerEvent(t, { clientX: x, clientY: y, bubbles: true, pointerId: 1 });
    chip.dispatchEvent(ev('pointerdown', c.left + 5, c.top + 5)); window.dispatchEvent(ev('pointermove', (c.left + s.left) / 2, (c.top + s.top) / 2)); window.dispatchEvent(ev('pointermove', s.left + s.width / 2, s.top + s.height / 2)); window.dispatchEvent(ev('pointerup', s.left + s.width / 2, s.top + s.height / 2)); await w(60); };
  async function answer(ques, wrong, useDrag) {
    const t = ques.type || 'mcq';
    if (t === 'tf') { const tiles = qa('.tile'); tiles[(ques.answer ? 0 : 1) ^ (wrong ? 1 : 0)].click(); }
    else if (t === 'fill') { const slots = qa('.slot'); for (let k = 0; k < slots.length; k++) { const word = wrong ? ques.bank.find((b) => b !== ques.answers[k] && !slots.some((s) => s.textContent === b)) : ques.answers[k]; const chip = qa('.wchip').find((c) => c.dataset.w === word && !c.classList.contains('used'));
        if (useDrag && k === 0) await pointerDrag(chip, slots[k]); else { chip.dispatchEvent(new PointerEvent('pointerdown', { clientX: 1, clientY: 1, bubbles: true })); window.dispatchEvent(new PointerEvent('pointerup', { clientX: 1, clientY: 1, bubbles: true })); await w(30); slots[k].click(); } } }
    else { const opts = qa(t === 'image' ? '.tile' : '.opt'); ques.options.forEach((o, k) => { const want = wrong ? (!o.correct && k === ques.options.findIndex((x) => !x.correct)) : o.correct; if (want) opts[k].click(); }); }
    await w(60); if (q('.submit button').disabled) throw new Error('submit disabled for ' + t);
  }
  async function questions(item, wrongOn) {
    await next(); const kinds = [];
    for (let i = 0; i < item.questions.length; i++) { const ques = item.questions[i]; kinds.push(ques.type || 'mcq'); await answer(ques, i === wrongOn, i === 2); q('.submit button').click(); await w(100); if (q('#next').disabled) throw new Error('quiz next locked'); const fb = q('.owlbox .bubble') ? q('.owlbox .bubble').textContent.slice(0, 28) : ''; await next(); if (i === item.questions.length - 1) break; if (i === wrongOn) kinds[i] += '(wrong:' + fb.slice(0, 14) + ')'; }
    const txt = q('.result').innerText.split('\n').slice(0, 2).join(' '); await next(); return kinds.join(',') + ' => ' + txt;
  }
  for (const t of mod.topics) for (const it of t.items) {
    ictl.runItem(mod, t, it); await w(400);
    if (it.type === 'lesson') { await lesson(it); log(t.id + ':' + it.id, 'ok'); } else log(t.id + ':' + it.id, await questions(it, t.id === 't1' ? 1 : -1));
    if (!q('.map')) throw new Error('did not return to map after ' + it.id);
  }
  ictl.runItem(mod, null, { ...mod.game, type: 'game', title: 'Module game' }); await w(600);
  if (window.__room) { const R = window.__room, names = ['__tree', '__buzz', '__hang', '__mil', '__tower']; const out = [];
    for (let i = 0; i < R.games; i++) { delete window.__tree; R.open(i); await w(300); const key = ['__tree', '__buzz', '__hang', '__mil', '__tower'].find((n) => window[n] && !window[n]._used); const G = window[key]; G._used = true; G.run(); for (let z = 0; z < 600 && !G.done; z++) await w(100); out.push(key.slice(2) + ':' + (G.done ? 'ok' : 'FAILED')); }
    log('game result', 'room ' + out.join(' ') + (R.passed ? '' : ' NOT PASSED')); await next(); }
  else if (window.__tree) { const G = window.__tree; G.run(); for (let z = 0; z < 400 && !G.done; z++) await w(100); log('game result', G.done ? 'tree game finished' : 'FAILED'); await next(); }
  else if (window.__fgame) { const G = window.__fgame; G.run(); for (let z = 0; z < 300 && !G.done; z++) await w(100); log('game result', G.done ? 'fusion game finished' : 'FAILED'); await next(); }
  else {
  for (let r = 0; r < mod.game.rounds.length; r++) { const ans = mod.game.rounds[r].answer.toUpperCase(); const keys = r === 1 ? 'QZXJWBMKF'.split('').filter((c) => !ans.includes(c)).slice(0, 6) : [...new Set(ans.split(''))]; for (const ch of keys) qa('.key').find((k) => k.textContent === ch).click(); await w(100); log('game round ' + (r + 1), q('.gamefb').innerText.split('\n')[0]); q('.gamefb button').click(); await w(300); }
  log('game result', q('.result').innerText.split('\n').slice(0, 2).join(' ')); await next(); }
  delete window.__mil; ictl.runItem(mod, null, { type: 'assessment', title: 'Module assessment', ...mod.assessment }); await w(400); await next();
  for (let i = 0; i < mod.assessment.questions.length; i++) { await answer(mod.assessment.questions[i], i === 1 || i === 6, false); q('.submit button').click(); await w(100); }
  log('assessment', q('.result').innerText.replace(/\s*\n+\s*/g, ' | ').slice(0, 300)); await next();
  await w(300); if (window.__mil) { const G = window.__mil; G.run(); for (let z = 0; z < 600 && !G.done; z++) await w(100); log('millionaire', G.done ? 'bonus round finished' : 'FAILED'); await next(); await w(300); if (!q('.map')) throw new Error('did not return to the map after the millionaire round'); }   // bonus round after the assessment
  return JSON.stringify({ out, done: qa('.leaf.done').length, leaves: qa('.leaf').length, errs }, null, 1);
})()
