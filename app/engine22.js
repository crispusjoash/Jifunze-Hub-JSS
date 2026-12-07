// engine22.js: the Fusion "plant trees, reduce CO2" game, rebuilt with our own questions. In Fusion the same game movie is reused in every course with a different question set
// (IIE, UCB and Word all ship the identical file). Instructions -> Play Game -> every correct answer plants a tree and lowers the CO2 meter -> "Well Done!" or "Try Again!".
// Module game = this game, built automatically from the module's own assessment questions (mcq and true/false).
(function () {
  const PASS = 0.6, MAXQ = 10;
  const treeSvg = (s, k) => { const c = ['#2f8f3a', '#3da64a', '#277a31'][k % 3]; return `<svg viewBox="0 0 60 80" width="${s}" height="${s * 1.33}"><rect x="27" y="46" width="7" height="30" rx="2" fill="#7a4a24"/><circle cx="30" cy="30" r="22" fill="${c}"/><circle cx="18" cy="42" r="14" fill="${c}" opacity=".95"/><circle cx="43" cy="42" r="14" fill="${c}" opacity=".95"/><circle cx="24" cy="24" r="9" fill="#5cc062" opacity=".55"/></svg>`; };
  const smogSvg = (s) => `<svg viewBox="0 0 80 50" width="${s}" height="${s * .62}"><g fill="#6d6d78" opacity=".85"><circle cx="24" cy="30" r="16"/><circle cx="42" cy="22" r="18"/><circle cx="58" cy="32" r="14"/><rect x="14" y="30" width="54" height="16" rx="8"/></g></svg>`;
  function bank(mod, max) {
    const out = []; const take = (q) => { if (!q || !q.q || q.kcpeDiagram) return; const t = q.type || 'mcq';
      if (t === 'tf') out.push({ q: q.q, opts: [{ t: 'True', ok: q.answer === true }, { t: 'False', ok: q.answer === false }] });
      else if (t === 'mcq' && q.options) { const ok = q.options.filter((o) => o.correct), bad = q.options.filter((o) => !o.correct); if (!ok.length || !bad.length) return; const k = out.length, pick = ok[k % ok.length]; const wrongs = bad.slice(0, 3);
        const opts = [{ t: pick.text, ok: true }, ...wrongs.map((w) => ({ t: w.text, ok: false }))]; const r = (k * 7 + 3) % opts.length; out.push({ q: q.q, opts: opts.slice(r).concat(opts.slice(0, r)) }); } };
    ((mod.assessment && mod.assessment.questions) || []).forEach(take);
    mod.topics.forEach((t) => t.items.forEach((i) => i.type === 'quiz' && (i.questions || []).forEach(take)));
    const seen = new Set(), uniq = out.filter((x) => (seen.has(x.q) ? false : seen.add(x.q)));
    // spread the picks across the bank so every topic is represented
    const n = Math.min(max || MAXQ, uniq.length), step = uniq.length / n; return Array.from({ length: n }, (_, i) => uniq[Math.floor(i * step)]);
  }
  window.__gbank = bank;
  kinds.treegame = (p, v, api) => {
    const sc = el('div', 'scene treegame'); v.append(sc); const Q = p.questions, N = Q.length, fast = () => !!window.ictlFast;
    let k = -1, right = 0, cur = 0, locked = true, finished = false;
    sc.innerHTML = `<div class="tg-sky"></div><svg class="tg-hills" viewBox="0 0 1014 160" preserveAspectRatio="none"><path d="M0,70 C160,10 300,100 480,60 S820,10 1014,60 V160 H0 Z" fill="#3f9a45"/><path d="M0,110 C200,70 360,130 560,98 S860,70 1014,104 V160 H0 Z" fill="#2f8a3b"/></svg><div class="tg-land"></div>
      <div class="tg-title">${esc(p.title || 'Plant trees, cut CO2')}</div>
      <div class="tg-gauge"><div class="lab">CO2 emission</div><div class="bar"><i></i></div><div class="pct"><b>100</b> %</div></div>
      <div class="tg-card"></div><div class="tg-msg"></div>
      <div class="tg-intro"><h2>Instructions</h2><p>${p.intro || 'Answer each question. Every <b>correct</b> answer plants a tree and lowers the <b>CO2 emission</b>. Plant enough trees to win!'}</p><button class="tg-play">Play Game ▶</button></div>`;
    const land = sc.querySelector('.tg-land'), card = sc.querySelector('.tg-card'), msg = sc.querySelector('.tg-msg'), gauge = sc.querySelector('.tg-gauge'), bar = el('div', 'fsn-bar', '<span>Click Play Game to start.</span>'); sc.append(bar);
    const co2 = () => Math.round(100 - 100 * right / N); const setGauge = () => { gauge.querySelector('.bar i').style.height = co2() + '%'; gauge.querySelector('.pct b').textContent = co2(); };
    const slotX = (i) => 46 + (i * 91) % 880 + (i % 2 ? 18 : 0);
    const plant = (i) => { const t = el('div', 'tg-tree', treeSvg(78 + (i % 3) * 14, i)); t.style.left = slotX(i) + 'px'; t.style.bottom = (28 + (i % 3) * 16) + 'px'; land.append(t); };
    const smog = () => { const s = el('div', 'tg-smog', smogSvg(120)); s.style.left = (80 + Math.random() * 700) + 'px'; s.style.top = (70 + Math.random() * 90) + 'px'; land.append(s); setTimeout(() => s.remove(), 2600); };
    const show = () => { locked = false; const q = Q[k]; card.innerHTML = `<div class="n">Question ${k + 1} of ${N}</div><div class="q">${q.q}</div><div class="o">${q.opts.map((o, i) => `<button data-i="${i}"><span>${'ABCD'[i]}</span>${esc(o.t)}</button>`).join('')}</div>`; card.classList.remove('in'); void card.offsetWidth; card.classList.add('in'); msg.className = 'tg-msg'; msg.textContent = '';
      bar.innerHTML = '<span>Choose the correct answer.</span>';
      card.querySelectorAll('button').forEach((b) => { b.onclick = () => { if (locked) return; locked = true; const o = q.opts[+b.dataset.i]; sfx.play('click');
        if (o.ok) { b.classList.add('ok'); right++; plant(cur++); setGauge(); sfx.play('cheer'); msg.className = 'tg-msg on good'; msg.textContent = right === N ? 'Brilliant! You planted a tree for every question.' : `Great! You planted a tree and helped reduce CO2 emissions to ${co2()}%.`; }
        else { b.classList.add('bad'); card.querySelectorAll('button').forEach((x, j) => { if (q.opts[j].ok) x.classList.add('ok'); }); sfx.play('bad'); smog(); msg.className = 'tg-msg on bad'; msg.textContent = 'Not this time. The correct answer is shown in green. Keep going!'; }
        setTimeout(next, fast() ? 40 : 1900); }; }); };
    const end = () => { finished = true; const pct = right / N, win = pct >= PASS, stars = pct >= 0.9 ? 3 : pct >= PASS ? 2 : pct >= 0.4 ? 1 : 0; card.innerHTML = `<div class="res ${win ? 'win' : 'lose'}"><h2>${win ? 'Well Done!' : 'Try Again!'}</h2><div class="stars">${[1, 2, 3].map((i) => `<i class="${i <= stars ? 'on' : ''}">★</i>`).join('')}</div><p>${win ? `You have successfully planted enough trees and helped the environment by reducing CO2 emissions to <b>${co2()}%</b>.` : 'Sorry! You did not manage to plant enough trees to help the environment. Give it another go by clicking the Play Again button below.'}</p><p class="sc">You answered <b>${right}</b> of <b>${N}</b> correctly.</p><button class="tg-again">Play Again ↻</button></div>`; card.classList.add('in'); msg.className = 'tg-msg';
      card.querySelector('.tg-again').onclick = () => { sfx.play('click'); reset(); begin(); }; bar.innerHTML = '<span>Click on next to proceed</span>'; bar.classList.add('ready'); api.record(win); sfx.play(win ? 'cheer' : 'bad'); api.unlock(); };
    const next = () => { k++; if (k >= N) return end(); show(); };
    const reset = () => { k = -1; right = 0; cur = 0; finished = false; land.innerHTML = ''; setGauge(); bar.classList.remove('ready'); };
    const begin = () => { sc.querySelector('.tg-intro').classList.add('gone'); next(); };
    sc.querySelector('.tg-play').onclick = () => { sfx.play('click'); begin(); }; setGauge();
    window.__tree = { run() { const loop = () => { if (finished) return; if (!sc.querySelector('.tg-intro.gone')) { sc.querySelector('.tg-play').click(); } else if (!locked && k >= 0 && k < N) { const q = Q[k], b = card.querySelectorAll('button')[q.opts.findIndex((o) => o.ok)]; b && b.click(); } setTimeout(loop, 70); }; loop(); }, get done() { return finished; }, get n() { return N; } };
    return { gate: true };
  };
  // the module game: use the tree game with the module's own questions (unless a custom fusion page is supplied)
  const base = playGame; playGame = function (mod, item, strip, done) { if (item.fusion && item.fusion.type === 'fgame' && !item.useTools) { /* Tool Rush kept available via item.useTools */ }
    const qs = bank(mod); if (qs.length >= 4 && !item.useTools) return playLesson(mod, { pages: [{ type: 'treegame', title: 'Plant trees, cut CO2', questions: qs }] }, strip, done); return base(mod, item, strip, done); };
})();
