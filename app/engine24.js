// engine24.js: the rest of Fusion ICT's game family, rebuilt with each module's own questions.
//   buzzer      "Help your friend win all 10 prizes" (answer before the clock runs out, a prize shelf fills up)
//   hangman     "Hangman's adventures" (fill the blanks from the letter panel; wrong letters cost lives)  - drawn as a balloon dropping sandbags
//   millionaire money ladder with safe levels and the 50/50 and Ask-the-class lifelines
//   gamehub     the module game room: pick any of the four games (tree game from engine22 included); finishing one passes the game
(function () {
  const PASS = 0.6, fast = () => !!window.ictlFast, wait = (f, ms) => setTimeout(f, fast() ? 30 : ms);
  const shuffle = (a) => { const r = a.slice(); for (let i = r.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [r[i], r[j]] = [r[j], r[i]]; } return r; };
  const letters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ';
  const result = (win, big, small, again) => `<div class="gm-res ${win ? 'win' : 'lose'}"><h2>${win ? 'Well done!' : 'Try again!'}</h2><div class="big">${big}</div><p>${small}</p><button class="gm-again">${again || 'Play again'}</button></div>`;
  const finish = (api, bar, win) => { api.record(win); sfx.play(win ? 'cheer' : 'bad'); if (win) { bar.innerHTML = '<span>Click on next to proceed</span>'; bar.classList.add('ready'); api.unlock(); } else bar.innerHTML = '<span>Press Play again. You need 60% to pass.</span>'; };

  // ---------- 1. buzzer game ----------
  const PRIZES = ['🎒', '📱', '⚽', '🎧', '⌚', '📚', '🎁', '🚲', '💻', '🏆'];
  kinds.buzzer = (p, v, api) => {
    const sc = el('div', 'scene gm gm-buzz'); v.append(sc); const Q = p.questions, N = Q.length, T = p.time || 15; let k = -1, won = 0, locked = true, timer = null, left = 0, finished = false;
    sc.innerHTML = `<div class="gm-title">${esc(p.title || 'Win all the prizes')}</div><div class="gm-shelf">${Q.map((_, i) => `<span class="pz" data-i="${i}">${PRIZES[i % 10]}</span>`).join('')}</div>
      <div class="gm-timer"><i></i><b></b></div><div class="gm-card"></div>
      <div class="gm-intro"><h2>Help your friend win all ${N} prizes</h2><p>Answer as many questions as you can before the time is up. Every correct answer wins a prize!</p><button class="gm-go">START GAME</button></div>`;
    const card = sc.querySelector('.gm-card'), tbar = sc.querySelector('.gm-timer i'), tnum = sc.querySelector('.gm-timer b'), bar = el('div', 'fsn-bar', '<span>Click START GAME.</span>'); sc.append(bar);
    const stop = () => { clearInterval(timer); timer = null; };
    const show = () => { locked = false; const q = Q[k]; left = T; card.innerHTML = `<div class="n">Question ${k + 1} of ${N}</div><div class="q">${q.q}</div><div class="o">${q.opts.map((o, i) => `<button data-i="${i}"><span>${letters[i]}</span>${o.t}</button>`).join('')}</div>`;
      const tick = () => { tbar.style.width = (100 * left / T) + '%'; tnum.textContent = Math.max(0, Math.ceil(left)); tbar.parentNode.classList.toggle('low', left <= 5); };
      tick(); stop(); if (!fast()) timer = setInterval(() => { left -= .25; tick(); if (left <= 0) { stop(); answer(null); } }, 250);
      card.querySelectorAll('button').forEach((b) => b.onclick = () => answer(+b.dataset.i)); bar.innerHTML = '<span>Hit the right answer before the time is up.</span>'; };
    const answer = (i) => { if (locked) return; locked = true; stop(); const q = Q[k], good = i !== null && q.opts[i].ok; sfx.play(good ? 'cheer' : 'bad');
      card.querySelectorAll('button').forEach((b, j) => { if (q.opts[j].ok) b.classList.add('ok'); else if (j === i) b.classList.add('bad'); });
      if (good) { won++; sc.querySelector(`.pz[data-i="${k}"]`).classList.add('won'); } else card.insertAdjacentHTML('beforeend', `<div class="gm-flash">${i === null ? "Time's up!" : 'Sorry!'}</div>`); wait(next, 1500); };
    const next = () => { k++; if (k >= N) return end(); show(); };
    const end = () => { finished = true; stop(); const win = won / N >= PASS; card.innerHTML = result(win, `${won} / ${N} prizes`, win ? 'Your friend takes the prizes home.' : 'Your friend needs at least 6 prizes.'); card.querySelector('.gm-again').onclick = () => { sfx.play('click'); k = -1; won = 0; finished = false; sc.querySelectorAll('.pz').forEach((z) => z.classList.remove('won')); bar.classList.remove('ready'); next(); }; finish(api, bar, win); };
    sc.querySelector('.gm-go').onclick = () => { sfx.play('click'); sc.querySelector('.gm-intro').classList.add('gone'); next(); };
    window.__buzz = { run() { const lp = () => { if (finished) return; if (!sc.querySelector('.gm-intro.gone')) sc.querySelector('.gm-go').click(); else if (!locked && k >= 0 && k < N) { const b = card.querySelectorAll('button'); b[Q[k].opts.findIndex((o) => o.ok)].click(); } setTimeout(lp, 30); }; lp(); }, get done() { return finished; } };
    return { gate: true };
  };

  // ---------- 2. hangman's adventures (balloon and sandbags) ----------
  const balloon = (lives) => { const bags = Array.from({ length: 6 }, (_, i) => i < lives ? `<g transform="translate(${34 + i * 14},128)"><line x1="0" y1="-10" x2="0" y2="-2" stroke="#6b4a2a"/><rect x="-5" y="0" width="10" height="11" rx="2" fill="#c8893a" stroke="#6b4a2a"/></g>` : '').join('');
    const y = (6 - lives) * 16; return `<svg viewBox="0 0 140 190" width="190"><rect y="168" width="140" height="22" fill="#79b45a"/><g transform="translate(0,${y})"><ellipse cx="70" cy="50" rx="46" ry="48" fill="#e5484d"/><path d="M70 2 C50 20 50 80 70 98 C90 80 90 20 70 2Z" fill="#ffd166"/><path d="M30 80 L50 118 M110 80 L90 118 M50 118 H90" stroke="#6b4a2a" fill="none" stroke-width="2"/><rect x="48" y="112" width="44" height="22" rx="3" fill="#a8742f" stroke="#6b4a2a"/>${bags}</g></svg>`; };
  kinds.hangman = (p, v, api) => {
    const sc = el('div', 'scene gm gm-hang'); v.append(sc); const W = p.words, N = W.length; let k = -1, solved = 0, lives = 6, guessed = new Set(), over = false, finished = false;
    sc.innerHTML = `<div class="gm-title">${esc(p.title || "Hangman's adventures")}</div><div class="hg-fig"></div><div class="hg-main"><div class="hg-q"></div><div class="hg-word"></div><div class="hg-keys"></div></div>
      <div class="gm-intro"><h2>Welcome to the balloon adventure!</h2><p>Answer each question by filling in the blanks with letters from the panel. Every wrong letter drops a sandbag and the balloon sinks. Choose wisely!</p><button class="gm-go">START GAME</button></div>`;
    const fig = sc.querySelector('.hg-fig'), qEl = sc.querySelector('.hg-q'), wEl = sc.querySelector('.hg-word'), kEl = sc.querySelector('.hg-keys'), bar = el('div', 'fsn-bar', '<span>Click START GAME.</span>'); sc.append(bar);
    const draw = () => { const w = W[k].a.toUpperCase(); wEl.innerHTML = [...w].map((c) => /[A-Z]/.test(c) ? `<i class="${guessed.has(c) || over ? 'on' : ''}">${guessed.has(c) || over ? c : ''}</i>` : c === ' ' ? '<u></u>' : `<i class="on pc">${c}</i>`).join(''); fig.innerHTML = balloon(lives) + `<div class="hg-lives">${'♥'.repeat(lives)}${'♡'.repeat(6 - lives)}</div>`; };
    const show = () => { guessed = new Set(); lives = 6; over = false; qEl.innerHTML = `<div class="n">Question ${k + 1} of ${N}</div>${W[k].q}`; kEl.innerHTML = [...letters].map((c) => `<button data-c="${c}">${c}</button>`).join(''); draw(); bar.innerHTML = '<span>Pick letters to fill in the answer.</span>';
      kEl.querySelectorAll('button').forEach((b) => b.onclick = () => guess(b.dataset.c, b)); };
    const guess = (c, b) => { if (over || b.disabled) return; b.disabled = true; sfx.play('click'); guessed.add(c); const w = W[k].a.toUpperCase(); const hit = w.includes(c); b.classList.add(hit ? 'ok' : 'bad'); if (!hit) { lives--; sfx.play('bad'); }
      const done = [...w].every((x) => !/[A-Z]/.test(x) || guessed.has(x)); if (done) { solved++; over = true; draw(); sfx.play('cheer'); qEl.insertAdjacentHTML('beforeend', '<div class="gm-flash good">That is correct! You are good at this.</div>'); wait(next, 1700); } else if (lives <= 0) { over = true; draw(); qEl.insertAdjacentHTML('beforeend', '<div class="gm-flash">That is not right. Try again with the next question.</div>'); wait(next, 2200); } else draw(); };
    const next = () => { k++; if (k >= N) return end(); show(); };
    const end = () => { finished = true; const win = solved / N >= PASS, main = sc.querySelector('.hg-main'); main.style.display = 'none'; const rb = el('div', 'hg-resbox', result(win, `${solved} / ${N} answers`, win ? 'Well done! The balloon sails on.' : 'The balloon landed too soon. Try again.')); sc.append(rb); fig.innerHTML = balloon(win ? 6 : 1);
      rb.querySelector('.gm-again').onclick = () => { sfx.play('click'); rb.remove(); main.style.display = ''; k = -1; solved = 0; finished = false; bar.classList.remove('ready'); next(); }; finish(api, bar, win); };
    sc.querySelector('.gm-go').onclick = () => { sfx.play('click'); sc.querySelector('.gm-intro').classList.add('gone'); next(); };
    window.__hang = { run() { const lp = () => { if (finished) return; if (!sc.querySelector('.gm-intro.gone')) sc.querySelector('.gm-go').click(); else if (!over && k >= 0 && k < N) { const w = W[k].a.toUpperCase(), need = [...w].find((x) => /[A-Z]/.test(x) && !guessed.has(x)); if (need) kEl.querySelector(`button[data-c="${need}"]`) && kEl.querySelector(`button[data-c="${need}"]`).click(); } setTimeout(lp, 30); }; lp(); }, get done() { return finished; } };
    return { gate: true };
  };

  // ---------- 3. millionaire ----------
  const LADDER = [1000, 2000, 5000, 10000, 20000, 50000, 100000, 250000, 500000, 1000000], SAFE = [3, 6];
  const kes = (n) => 'KSh ' + n.toLocaleString('en-US');
  kinds.millionaire = (p, v, api) => {
    const sc = el('div', 'scene gm gm-mil'); v.append(sc); const Q = p.questions, N = Math.min(Q.length, 10), ladder = LADDER.slice(10 - N); let k = -1, locked = true, finished = false, used = { half: false, class: false };
    sc.innerHTML = `<div class="gm-title">${esc(p.title || 'Who wants to be a millionaire?')}</div><ol class="ml-ladder">${ladder.map((m, i) => `<li data-i="${i}" class="${SAFE.includes(i) ? 'safe' : ''}"><span>${i + 1}</span>${kes(m)}</li>`).reverse().join('')}</ol>
      <div class="ml-life"><button class="half">50/50</button><button class="cls">Ask the class</button></div><div class="gm-card ml-card"></div>
      <div class="gm-intro"><h2>Who wants to be a millionaire?</h2><p>Answer ${N} questions to climb the money ladder. Wrong answers drop you to the last safe level. Use <b>50/50</b> and <b>Ask the class</b> once each.</p><button class="gm-go">START GAME</button></div>`;
    const card = sc.querySelector('.ml-card'), bar = el('div', 'fsn-bar', '<span>Click START GAME.</span>'); sc.append(bar);
    const mark = () => sc.querySelectorAll('.ml-ladder li').forEach((li) => { const i = +li.dataset.i; li.classList.toggle('cur', i === k); li.classList.toggle('done', i < k); });
    const life = () => { sc.querySelector('.half').disabled = used.half || locked || Q[k].opts.length < 3; sc.querySelector('.cls').disabled = used.class || locked; };
    const show = () => { locked = false; const q = Q[k]; card.innerHTML = `<div class="n">Question ${k + 1} for ${kes(ladder[k])}</div><div class="q">${q.q}</div><div class="o">${q.opts.map((o, i) => `<button data-i="${i}"><span>${letters[i]}</span>${o.t}</button>`).join('')}</div><div class="ml-poll"></div>`; mark(); life(); bar.innerHTML = '<span>Choose your answer.</span>';
      card.querySelectorAll('.o button').forEach((b) => b.onclick = () => pick(+b.dataset.i)); };
    const pick = (i) => { if (locked) return; locked = true; life(); const q = Q[k], good = q.opts[i].ok; card.querySelectorAll('.o button').forEach((b, j) => { if (q.opts[j].ok) b.classList.add('ok'); else if (j === i) b.classList.add('bad'); }); sfx.play(good ? 'cheer' : 'bad'); wait(() => good ? (k + 1 >= N ? end(N) : next()) : end(k), 1500); };
    const next = () => { k++; show(); };
    const end = (reached) => { finished = true; let safe = -1; SAFE.forEach((s) => { if (reached > s) safe = s; }); if (reached >= N) safe = N - 1; const won = safe >= 0 ? ladder[safe] : 0, win = reached / N >= PASS; locked = true;
      card.innerHTML = result(win, kes(won), win ? (reached >= N ? 'You are a millionaire! Every question correct.' : 'You reached the safe level and you take the money home.') : 'You went home with very little. Try again!'); card.querySelector('.gm-again').onclick = () => { sfx.play('click'); k = -1; finished = false; used = { half: false, class: false }; bar.classList.remove('ready'); next(); }; finish(api, bar, win); };
    sc.querySelector('.half').onclick = () => { if (locked || used.half) return; used.half = true; sfx.play('click'); const q = Q[k], bad = q.opts.map((o, i) => (o.ok ? -1 : i)).filter((i) => i >= 0); shuffle(bad).slice(0, Math.max(1, q.opts.length - 2)).forEach((i) => { const b = card.querySelectorAll('.o button')[i]; b.disabled = true; b.classList.add('gone'); }); life(); };
    sc.querySelector('.cls').onclick = () => { if (locked || used.class) return; used.class = true; sfx.play('click'); const q = Q[k], n = q.opts.length, pct = q.opts.map((o) => (o.ok ? 55 + Math.random() * 25 : Math.random() * 20)), tot = pct.reduce((a, b) => a + b, 0);
      card.querySelector('.ml-poll').innerHTML = q.opts.map((o, i) => `<div><span>${letters[i]}</span><i style="width:${Math.round(100 * pct[i] / tot)}%"></i><b>${Math.round(100 * pct[i] / tot)}%</b></div>`).join(''); life(); };
    sc.querySelector('.gm-go').onclick = () => { sfx.play('click'); sc.querySelector('.gm-intro').classList.add('gone'); next(); };
    window.__mil = { run() { const lp = () => { if (finished) return; if (!sc.querySelector('.gm-intro.gone')) sc.querySelector('.gm-go').click(); else if (!locked && k >= 0) { const b = card.querySelectorAll('.o button'); b[Q[k].opts.findIndex((o) => o.ok)].click(); } setTimeout(lp, 30); }; lp(); }, get done() { return finished; } };
    return { gate: true };
  };

  // ---------- 4. game room ----------
  const GAMES = [{ id: 'treegame', name: 'Plant trees', blurb: 'Every correct answer plants a tree and cuts CO2.', ico: '🌳' }, { id: 'buzzer', name: 'Win the prizes', blurb: 'Beat the clock and win all 10 prizes.', ico: '🎁' }, { id: 'hangman', name: "Balloon adventure", blurb: 'Fill the blanks before the sandbags run out.', ico: '🎈' }, { id: 'millionaire', name: 'Millionaire', blurb: 'Climb the money ladder with two lifelines.', ico: '💰' }];
  kinds.gamehub = (p, v, api) => {
    const room = el('div', 'scene gm gm-room'); v.append(room);
    const menu = () => { v.querySelectorAll(':scope > .gm-game').forEach((n) => n.remove()); room.style.display = ''; room.innerHTML = `<div class="gm-title">Game room</div><p class="gm-sub">Choose a game. All of them use this module's questions. Finish any one with 60% or more to pass.</p><div class="gm-menu">${p.games.map((g, i) => `<button data-i="${i}"><span class="ico">${g.ico}</span><b>${g.name}</b><em>${g.blurb}</em></button>`).join('')}</div>`; room.querySelectorAll('.gm-menu button').forEach((b) => b.onclick = () => open(p.games[+b.dataset.i])); };
    let passed = false; const sub = { ...api, unlock() { passed = true; api.unlock(); } };
    const open = (g) => { sfx.play('click'); room.style.display = 'none'; const wrap = el('div', 'gm-game'); v.append(wrap); const back = el('button', 'gm-back', '◀ All games'); back.onclick = () => { delete window.__tree; menu(); }; wrap.append(back); kinds[g.id](g.page, wrap, sub); };
    menu(); window.__room = { open: (i) => open(p.games[i]), get games() { return p.games.length; }, get passed() { return passed; } };
    return { gate: true };
  };

  // module game: every module gets the room (the questions come from the module's own assessment and quizzes)
  const prev = playGame; playGame = function (mod, item, strip, done) {
    const all = window.__gbank ? window.__gbank(mod, 10) : []; if (all.length < 4) return prev(mod, item, strip, done);
    const words = window.__gbank(mod, 60).filter((q) => { const a = q.opts.find((o) => o.ok); return a && q.opts.length >= 3 && /^[A-Za-z][A-Za-z '’\-]{2,22}$/.test(a.t.trim()) && a.t.trim().length <= 22; }).slice(0, 8).map((q) => ({ q: q.q, a: q.opts.find((o) => o.ok).t.trim() }));
    const games = [{ ...GAMES[0], page: { type: 'treegame', title: 'Plant trees, cut CO2', questions: all } }, { ...GAMES[1], page: { type: 'buzzer', title: 'Win all the prizes', questions: shuffle(all) } }];
    if (words.length >= 4) games.push({ ...GAMES[2], page: { type: 'hangman', title: "Balloon adventure", words } });
    const mc = all.filter((q) => q.opts.length >= 3), ml = mc.length >= 6 ? mc : all; if (ml.length >= 6) games.push({ ...GAMES[3], page: { type: 'millionaire', title: 'Who wants to be a millionaire?', questions: ml.slice(0, 10) } });
    return playLesson(mod, { pages: [{ type: 'gamehub', games }] }, strip, done);
  };
})();
