// engine27.js: Fusion ICT's four games rebuilt screen for screen with Fusion's own graphics (app/fusion/*, copied by scripts/fusion-assets.py)
// and each module's own questions. Rules follow the decompiled Fusion scripts (JPEXS).
//   hangman      "Hangman's adventures": the clue is towed by a plane; vowels are given, the learner picks consonants; wrong letters
//                move Hangman's island adventure towards the shark (6 wrong = caught); the word solved = the boat comes
//   buzzer       "Help your friend win all 10 prizes": True / False statements answered on two buzzers before the clock runs out
//   treegame     "Plant trees, cut CO2": every right answer plants a tree on the island and lowers the CO2 meter
//   millionaire  "Who wants to be a millionaire?": money ladder, 30 s timer, Final answer?, walk away, 50:50 / Phone a friend / Ask the audience
// The module game room offers hangman, buzzer and tree (Fusion's module games); millionaire runs after the module assessment (Fusion puts it in the quiz section).
(function () {
  // timers belong to the game page: once the game scene has left the page every timer stops, so no beeps or time-up sounds carry on after leaving
  const gameOn = () => !!document.querySelector('.scene.fz, .gm-game');
  const setInterval = (f, ms) => { const id = window.setInterval(() => { if (!gameOn()) { window.clearInterval(id); return; } f(); }, ms); return id; };
  const setTimeout = (f, ms) => window.setTimeout(() => { if (gameOn()) f(); }, ms);
  const PASS = 0.6, fast = () => !!window.ictlFast, later = (f, ms) => setTimeout(f, fast() ? 25 : ms);
  const F = (g, n) => `fusion/${g}/${n}.png`, shuffle = (a) => { const r = a.slice(); for (let i = r.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [r[i], r[j]] = [r[j], r[i]]; } return r; };
  const plain = (h) => { const d = document.createElement('div'); d.innerHTML = h; return d.textContent; };
  const bar = (sc, t, ready) => { let b = sc.querySelector('.fsn-bar'); if (!b) { b = el('div', 'fsn-bar'); sc.append(b); } b.innerHTML = `<span>${t}</span>`; b.classList.toggle('ready', !!ready); };
  const pass = (api, sc, win) => { api.record(win); sfx.play(win ? 'cheer' : 'bad'); if (win) { api.unlock(); bar(sc, 'Click on Next to continue.', true); } else bar(sc, 'Play again: you need 60% to pass.'); };
  const type = (elm) => (window.typeText ? window.typeText(elm) : null);

  // =============== HANGMAN'S ADVENTURES ===============
  const VOW = 'AEIOU', KEYS = 'BCDFGHJKLMNPQRSTVWXYZ';
  const STAGE = [ // what the island looks like after n wrong letters (Hangman pose, threats)
    { pose: 'happy', extra: [] }, { pose: 'nervous', extra: ['sharkfar'] }, { pose: 'nervous', extra: ['shark'] }, { pose: 'umbrella', extra: ['shark', 'rain'] },
    { pose: 'panic', extra: ['shark', 'rain', 'croc'] }, { pose: 'worried', extra: ['shark', 'croc'] }, { pose: 'sharkeat', extra: ['splash'] }];
  kinds.hangman = (p, v, api) => {
    const sc = el('div', 'scene fz hg2'); v.append(sc); const W = p.words, N = W.length; let k = -1, solved = 0, wrong = 0, got = new Set(), over = true, finished = false;
    const intro = () => { sc.innerHTML = `<div class="hg-cloud c1"></div><div class="hg-cloud c2"></div><div class="hg-cloud c3"></div><div class="hg-cloud c4"></div><img class="hg-ibird" src="${F('hang', 'bird')}" alt="">
      <div class="hg-card"><div class="hg-ball">How<br>to<br>play?</div><p>Welcome to Hangman's adventures! You can help Hangman enjoy his adventures. Answer each question by filling in the blanks using the correct letters from the panel at the bottom of the screen. Choose wisely, since every wrong choice could get Hangman into more trouble!</p></div>
      <img class="hg-iman" src="${F('hang', 'happy')}" alt=""><button class="hg-begin">Click to Begin...</button>`; bar(sc, 'Click to Begin to start the game.'); type(sc.querySelector('.hg-card p'));
      sc.querySelector('.hg-begin').onclick = () => { sfx.play('click'); play(); }; };
    const play = () => { sc.innerHTML = `<div class="hg-sky"><div class="hg-cloud c5"></div><div class="hg-cloud c6"></div><img class="hg-tbird" src="${F('hang', 'bird')}" alt=""><div class="hg-q">Q1</div>
        <div class="hg-banner"><div class="hg-clue"></div><div class="hg-word"></div></div><svg class="hg-plane" viewBox="0 0 120 50"><path d="M8 26 Q60 14 112 22 L118 28 Q60 38 8 32 Z" fill="#f2b9d3" stroke="#7a3e62" stroke-width="2"/><path d="M60 22 L78 4 L86 4 L76 24 Z M62 32 L80 46 L88 46 L76 30 Z" fill="#e58db6" stroke="#7a3e62" stroke-width="2"/><path d="M10 26 L2 14 L10 14 L20 25 Z" fill="#e58db6" stroke="#7a3e62" stroke-width="2"/><circle cx="96" cy="26" r="3" fill="#7fd0ff"/><circle cx="86" cy="26" r="3" fill="#7fd0ff"/><line x1="118" y1="26" x2="118" y2="26" stroke="#555"/></svg></div>
        <div class="hg-world"><svg class="hg-sea" viewBox="0 0 1014 220" preserveAspectRatio="none"><path d="M0 70 Q140 40 260 60 T520 66 T1014 58" stroke="#111" stroke-width="3" fill="none"/><path d="M250 64 Q300 120 330 216" stroke="#111" stroke-width="3" fill="none"/></svg>
        <svg class="hg-sun" viewBox="0 0 60 60"><g stroke="#f2d22b" stroke-width="3" fill="none"><path d="M30 30 m-4 0 a4 4 0 1 1 8 0 a8 8 0 1 1 -16 0 a12 12 0 1 1 24 0"/>${[0, 45, 90, 135, 180, 225, 270, 315].map((a) => `<line x1="30" y1="30" x2="${30 + 28 * Math.cos(a * Math.PI / 180)}" y2="${30 + 28 * Math.sin(a * Math.PI / 180)}" stroke-dasharray="4 14" stroke-dashoffset="-18"/>`).join('')}</g></svg>
        <img class="hg-palm" src="${F('hang', 'palm')}" alt=""><img class="hg-man" alt=""><div class="hg-threats"></div><div class="hg-say"></div></div>
        <div class="hg-keys">${[...KEYS].map((c) => `<button data-c="${c}">${c}</button>`).join('')}</div>`;
      sc.querySelectorAll('.hg-keys button').forEach((b) => { b.onclick = () => guess(b.dataset.c, b); }); k = -1; solved = 0; finished = false; next(); };
    const ans = () => W[k].a.toUpperCase();
    const drawWord = () => { sc.querySelector('.hg-word').innerHTML = [...ans()].map((c) => (c === ' ' ? '<u></u>' : /[A-Z]/.test(c) ? `<i class="${VOW.includes(c) || got.has(c) || over ? 'on' : ''}">${VOW.includes(c) || got.has(c) || over ? c : ''}</i>` : `<i class="on pc">${c}</i>`)).join(''); };
    const drawWorld = () => { const s = STAGE[Math.min(wrong, 6)]; const man = sc.querySelector('.hg-man'); man.src = F('hang', s.pose); man.className = 'hg-man ' + s.pose;
      sc.querySelector('.hg-threats').innerHTML = s.extra.map((x) => (x === 'rain' ? [0, 1, 2, 3, 4, 5].map((i) => `<img class="hg-drop" style="--i:${i}" src="${F('hang', 'drop')}" alt="">`).join('') : `<img class="hg-${x}" src="${F('hang', x)}" alt="">`)).join('');
      sc.querySelectorAll('.hg-life i').forEach((n, i) => n.classList.toggle('lost', i < wrong)); };
    const say = (t, good) => { const b = sc.querySelector('.hg-say'); b.className = 'hg-say on ' + (good ? 'good' : 'bad'); b.textContent = t; };
    const next = () => { k++; if (k >= N) return end(); got = new Set(); wrong = 0; over = false; sc.querySelector('.hg-q').textContent = 'Q' + (k + 1); sc.querySelector('.hg-clue').innerHTML = W[k].q; sc.querySelector('.hg-say').className = 'hg-say';
      sc.querySelectorAll('.hg-keys button').forEach((b) => { b.disabled = false; b.className = ''; }); sc.querySelector('.hg-banner').classList.remove('fly'); void sc.offsetWidth; sc.querySelector('.hg-banner').classList.add('fly'); sc.querySelector('.hg-plane').classList.remove('fly'); void sc.offsetWidth; sc.querySelector('.hg-plane').classList.add('fly');
      drawWord(); drawWorld(); sc.querySelectorAll('.hg-boat,.hg-sail').forEach((n) => n.remove()); bar(sc, `Question ${k + 1} of ${N}: pick the missing letters.`); };
    const guess = (c, b) => { if (over || b.disabled) return; b.disabled = true; const hit = ans().includes(c); b.classList.add(hit ? 'ok' : 'bad'); sfx.play(hit ? 'click' : 'bad'); if (hit) got.add(c); else wrong++;
      drawWord(); drawWorld(); const done = [...ans()].every((x) => !/[A-Z]/.test(x) || VOW.includes(x) || got.has(x));
      if (done) { over = true; solved++; sfx.play('cheer'); sc.querySelector('.hg-man').src = F('hang', 'cheer'); sc.querySelector('.hg-threats').innerHTML = ''; sc.querySelector('.hg-world').insertAdjacentHTML('beforeend', `<img class="hg-sail" src="${F('hang', 'sail')}" alt="">`); say("That's correct! You are good at this."); later(next, 2600); }
      else if (wrong >= 6) { over = true; drawWord(); say("That's not right. Try again with the next question."); later(next, 3000); } };
    const end = () => { finished = true; const win = solved / N >= PASS; sc.querySelector('.hg-keys').innerHTML = ''; sc.querySelector('.hg-man').src = F('hang', win ? 'happy' : 'worried'); sc.querySelector('.hg-threats').innerHTML = '';
      sc.querySelector('.hg-world').insertAdjacentHTML('beforeend', `<div class="hg-end ${win ? 'win' : 'lose'}"><h2>${win ? 'Well done!' : 'Sorry!'}</h2><p>${win ? `That's great! You answered ${solved} of ${N} questions. Hangman enjoyed his adventure.` : `That's too bad, you answered ${solved} of ${N}. You did not do well enough this time.`}</p><button class="hg-again">Try Again</button></div>`);
      sc.querySelector('.hg-again').onclick = () => { sfx.play('click'); play(); }; pass(api, sc, win); };
    intro();
    window.__hang = { run() { const lp = () => { if (finished) return; const bg = sc.querySelector('.hg-begin'); if (bg) bg.click(); else if (!over && k >= 0 && k < N) { const need = [...ans()].find((x) => /[A-Z]/.test(x) && !VOW.includes(x) && !got.has(x)); const b = need && sc.querySelector(`.hg-keys button[data-c="${need}"]`); if (b) b.click(); } setTimeout(lp, 40); }; lp(); }, get done() { return finished; } };
    return { gate: true };
  };

  // =============== BUZZER: HELP YOUR FRIEND WIN ALL 10 PRIZES ===============
  kinds.buzzer = (p, v, api) => {
    const sc = el('div', 'scene fz bz2'); v.append(sc); const Q = p.questions, N = Math.min(10, Q.length), T = p.time || 15; let k = -1, won = 0, locked = true, timer = null, left = 0, finished = false;
    sc.innerHTML = `<div class="bz-top"></div><div class="bz-wall"><img class="bz-num" src="${F('buzz', 'numbers')}" alt=""></div><div class="bz-floor"></div><div class="bz-yellow"></div>
      <img class="bz-host" src="${F('buzz', 'host')}" alt=""><button class="bz-btn t"><img src="${F('buzz', 'buzzer')}" alt=""><span>TRUE</span></button><button class="bz-btn f"><img src="${F('buzz', 'buzzer2')}" alt=""><span>FALSE</span></button>
      <div class="bz-prizes">${Array.from({ length: N }, (_, i) => `<span><img src="${F('buzz', 'p' + (i + 1))}" alt=""></span>`).join('')}</div>
      <div class="bz-panel"><div class="bz-clock"><b></b></div><div class="bz-qn"></div><div class="bz-qt"></div><div class="bz-res"></div></div>`;
    const panel = sc.querySelector('.bz-panel'), clock = sc.querySelector('.bz-clock b'), qn = sc.querySelector('.bz-qn'), qt = sc.querySelector('.bz-qt'), res = sc.querySelector('.bz-res'), prizes = [...sc.querySelectorAll('.bz-prizes span')];
    const stop = () => { clearInterval(timer); timer = null; };
    const intro = () => { panel.className = 'bz-panel intro'; qn.textContent = 'How to play?'; qt.innerHTML = `<b>Help your friend win all ${N} prizes.</b> Try to answer as many questions as possible by hitting the <b>TRUE</b> or <b>FALSE</b> buzzer before the time is up!`; type(qt);
      res.innerHTML = `<button class="bz-start"><img src="${F('buzz', 'flag')}" alt="START GAME"></button>`; res.querySelector('.bz-start').onclick = () => { sfx.play('click'); begin(); }; bar(sc, 'Click START GAME.'); };
    const begin = () => { k = -1; won = 0; finished = false; prizes.forEach((s) => s.className = ''); next(); };
    const next = () => { k++; if (k >= N) return end(); locked = false; const q = Q[k]; panel.className = 'bz-panel'; qn.textContent = `Question ${k + 1}`; qt.innerHTML = q.q; type(qt); res.innerHTML = ''; left = T; clock.textContent = T; clock.parentNode.classList.remove('low');
      stop(); if (!fast()) timer = setInterval(() => { left--; clock.textContent = Math.max(0, left); clock.parentNode.classList.toggle('low', left <= 5); if (left <= 0) { stop(); answer(null); } }, 1000); bar(sc, 'Hit the TRUE or FALSE buzzer.'); };
    const answer = (val) => { if (locked) return; locked = true; stop(); const q = Q[k], good = val !== null && val === q.ok; sfx.play(good ? 'cheer' : 'bad');
      if (good) { won++; prizes[k].className = 'won'; } else prizes[k].className = 'lost';
      res.innerHTML = `<img src="${F('buzz', good ? 'tick' : 'cross')}" alt=""><b>${good ? 'Well Done!' : val === null ? "Time's Up!" : 'Sorry.'}</b>${good ? '' : `<span>The answer is <b>${q.ok ? 'TRUE' : 'FALSE'}</b>.</span>`}`; later(next, 2200); };
    const end = () => { finished = true; stop(); const win = won / N >= PASS; panel.className = 'bz-panel end'; qn.textContent = win ? 'Well Done!' : "Time's Up!"; qt.innerHTML = `Your friend won <b>${won} of ${N}</b> prizes.${win ? '' : ' Answer at least 6 to pass.'}`; res.innerHTML = '<button class="bz-again">PLAY AGAIN!</button>';
      res.querySelector('.bz-again').onclick = () => { sfx.play('click'); begin(); }; pass(api, sc, win); };
    sc.querySelector('.bz-btn.t').onclick = () => { sc.querySelector('.bz-btn.t').classList.add('hit'); setTimeout(() => sc.querySelector('.bz-btn.t').classList.remove('hit'), 300); answer(true); };
    sc.querySelector('.bz-btn.f').onclick = () => { sc.querySelector('.bz-btn.f').classList.add('hit'); setTimeout(() => sc.querySelector('.bz-btn.f').classList.remove('hit'), 300); answer(false); };
    intro();
    window.__buzz = { run() { const lp = () => { if (finished) return; const st = sc.querySelector('.bz-start'); if (st) st.click(); else if (!locked && k >= 0 && k < N) sc.querySelector(Q[k].ok ? '.bz-btn.t' : '.bz-btn.f').click(); setTimeout(lp, 40); }; lp(); }, get done() { return finished; } };
    return { gate: true };
  };

  // =============== PLANT TREES, CUT CO2 ===============
  const TREES = ['tree1', 'tree2', 'tree3', 'tree4', 'tree5', 'tree6', 'palm', 'pine'];
  kinds.treegame = (p, v, api) => {
    const sc = el('div', 'scene fz tr2'); v.append(sc); const Q = p.questions, N = Q.length; let k = -1, right = 0, locked = true, finished = false;
    sc.innerHTML = `<img class="tr-cl a" src="${F('tree', 'cloud1')}" alt=""><img class="tr-cl b" src="${F('tree', 'cloud3')}" alt=""><img class="tr-cl c" src="${F('tree', 'cloud4')}" alt="">
      <img class="tr-city" src="${F('tree', 'city1')}" alt=""><div class="tr-smog"></div><img class="tr-island" src="${F('tree', 'island1')}" alt=""><div class="tr-land"></div>
      <div class="tr-meter"><div class="lab">CO<sub>2</sub> emission</div><div class="scale">${[100, 80, 60, 40, 20, 0].map((n) => `<i>${n}</i>`).join('')}</div><div class="tube"><b></b></div><div class="pct"><span>100</span>%</div></div>
      <div class="tr-card"></div><div class="tr-msg"></div>`;
    const card = sc.querySelector('.tr-card'), msg = sc.querySelector('.tr-msg'), land = sc.querySelector('.tr-land');
    const co2 = () => Math.round(100 - 100 * right / N); const gauge = () => { sc.querySelector('.tr-meter b').style.height = co2() + '%'; sc.querySelector('.tr-meter .pct span').textContent = co2(); sc.querySelector('.tr-smog').style.opacity = (co2() / 100) * 0.75; };
    const plant = (i) => { const t = el('img', 'tr-tree'); t.src = F('tree', TREES[i % TREES.length]); const slots = [[300, 46], [410, 54], [520, 50], [360, 66], [470, 70], [580, 64], [250, 62], [640, 58], [330, 80], [540, 84]], s = slots[i % slots.length]; t.style.left = s[0] + 'px'; t.style.bottom = s[1] + 'px'; t.style.height = (110 + (i % 3) * 22) + 'px'; land.append(t); };
    const intro = () => { card.className = 'tr-card intro'; card.innerHTML = `<h2>Instructions to play</h2><p>Do you know what global warming is? The planet is getting warmer, and to cool it down we need young and intelligent people like you. For each question you answer correctly, a tree will be planted. Trees take in carbon dioxide (CO<sub>2</sub>), a greenhouse gas, from the air and make the planet cooler. Answer the questions to plant more trees and reduce carbon emissions from 100% to 0%!</p><p>Click the Play button to begin.</p><div class="tr-go"><span>Play Game</span><button class="tr-play" aria-label="Play Game"></button></div>`; type(card.querySelector('p'));
      card.querySelector('.tr-play').onclick = () => { sfx.play('click'); begin(); }; bar(sc, 'Click Play Game to begin.'); };
    const begin = () => { k = -1; right = 0; finished = false; land.innerHTML = ''; gauge(); next(); };
    const next = () => { k++; if (k >= N) return end(); locked = false; const q = Q[k]; card.className = 'tr-card q'; msg.className = 'tr-msg';
      card.innerHTML = `<div class="n">Question ${k + 1} of ${N}</div><div class="qq">${q.q}</div><div class="o">${q.opts.map((o, i) => `<button data-i="${i}"><span>${'ABCD'[i]}</span>${o.t}</button>`).join('')}</div>`; type(card.querySelector('.qq'));
      card.querySelectorAll('button').forEach((b) => b.onclick = () => answer(+b.dataset.i)); bar(sc, 'Choose the correct answer.'); };
    const answer = (i) => { if (locked) return; locked = true; const q = Q[k], ok = q.opts[i].ok, bs = card.querySelectorAll('button'); bs[i].classList.add(ok ? 'ok' : 'bad'); if (!ok) bs[q.opts.findIndex((o) => o.ok)].classList.add('ok');
      if (ok) { right++; plant(right - 1); gauge(); sfx.play('cheer'); msg.className = 'tr-msg on good'; msg.textContent = `Great! You planted a tree and helped reduce CO2 emissions to ${co2()}%.`; }
      else { sfx.play('bad'); msg.className = 'tr-msg on bad'; msg.textContent = 'Sorry! That is not right, so no tree was planted.'; }
      later(next, 2300); };
    const end = () => { finished = true; const win = right / N >= PASS; card.className = 'tr-card end ' + (win ? 'win' : 'lose'); msg.className = 'tr-msg';
      card.innerHTML = win ? `<h2>Well Done!</h2><p>You planted ${right} trees and helped the environment by reducing CO<sub>2</sub> emissions to ${co2()}%.</p><button class="tr-again">Play Again</button>` : `<h2>Try Again!</h2><p>Sorry! You planted ${right} trees, which is not enough to help the environment. Give it another go by clicking on the Play Again button below.</p><button class="tr-again">Play Again</button>`;
      card.querySelector('.tr-again').onclick = () => { sfx.play('click'); begin(); }; pass(api, sc, win); };
    gauge(); intro();
    window.__tree = { run() { const lp = () => { if (finished) return; const pl = sc.querySelector('.tr-play'); if (pl) pl.click(); else if (!locked && k >= 0 && k < N) card.querySelectorAll('button')[Q[k].opts.findIndex((o) => o.ok)].click(); setTimeout(lp, 40); }; lp(); }, get done() { return finished; } };
    return { gate: true };
  };

  // =============== WHO WANTS TO BE A MILLIONAIRE? ===============
  const MONEY = ['100', '200', '300', '500', '1,000', '2,000', '4,000', '8,000', '16,000', '32,000', '64,000', '125,000', '250,000', '500,000', '1,000,000'];
  kinds.millionaire = (p, v, api) => {
    const sc = el('div', 'scene fz ml2'); v.append(sc); const Q = p.questions, N = Math.min(15, Q.length), ladder = MONEY.slice(15 - N), safe = [Math.floor(N / 3) - 1, Math.floor(2 * N / 3) - 1];
    let k = 0, locked = true, finished = false, timer = null, left = 30, used = {}, sel = -1, live = [0, 1, 2, 3];
    const stop = () => { clearInterval(timer); timer = null; }; const ksh = (s) => 'KSh ' + s;
    sc.innerHTML = `<img class="ml-stage" src="${F('mil', 'stage')}" alt=""><img class="ml-bokeh" src="${F('mil', 'bokeh')}" alt=""><div class="ml-body"></div>`;
    const body = sc.querySelector('.ml-body');
    const intro = () => { body.innerHTML = `<div class="ml-inst"><div class="ml-ih">INSTRUCTIONS</div><p>Try to win <b>KSh 1,000,000</b> by answering all ${N} questions correctly. You have three lifelines to help you along the way, and they are:</p>
      <div class="ml-li"><img src="${F('mil', 'phone')}" alt=""><p><b>Phone a friend:</b> ask your friend the question. He or she will give you the answer and say how sure they are.</p></div>
      <div class="ml-li"><img src="${F('mil', 'audience')}" alt=""><p><b>Ask the audience:</b> the audience votes for the answer they think is right.</p></div>
      <div class="ml-li"><img src="${F('mil', 'half')}" alt=""><p><b>50:50:</b> this lifeline removes two of the wrong answers.</p></div></div><button class="ml-playnow"><img src="${F('mil', 'play')}" alt="Play now"></button>`;
      type(body.querySelector('.ml-inst p')); body.querySelector('.ml-playnow').onclick = () => { sfx.play('click'); begin(); }; bar(sc, 'Click PLAY NOW to begin.'); };
    const begin = () => { k = 0; used = {}; finished = false; build(); load(); };
    const build = () => { body.innerHTML = `<ol class="ml-lad">${ladder.map((m, i) => `<li data-i="${i}" class="${safe.includes(i) ? 'safe' : ''}"><span>${i + 1}</span>${ksh(m)}</li>`).reverse().join('')}</ol>
      <div class="ml-lifes"><button data-l="half"><img alt=""></button><button data-l="phone"><img alt=""></button><button data-l="audience"><img alt=""></button></div>
      <img class="ml-host" src="${ART.has('baraka') ? ART.char('baraka', 'stand') : ''}" alt=""><div class="ml-timer"><b>30</b></div>
      <div class="ml-q"><span></span></div><div class="ml-opts">${[0, 1, 2, 3].map((i) => `<button class="ml-o" data-i="${i}"><em>${'ABCD'[i]}:</em><span></span></button>`).join('')}</div><div class="ml-pop"></div>`;
      body.querySelectorAll('.ml-o').forEach((b) => b.onclick = () => choose(+b.dataset.i)); body.querySelectorAll('.ml-lifes button').forEach((b) => b.onclick = () => life(b.dataset.l)); lifes(); };
    const lifes = () => body.querySelectorAll('.ml-lifes button').forEach((b) => { const l = b.dataset.l; b.querySelector('img').src = F('mil', used[l] ? l + '_used' : l); b.disabled = !!used[l] || locked || (l === 'half' && Q[k].opts.length < 3); });
    const pop = (html, btns) => { const pp = body.querySelector('.ml-pop'); pp.className = 'ml-pop on'; pp.innerHTML = `<div class="ml-pin">${html}</div><div class="ml-pb">${btns.map((b, i) => `<button data-i="${i}">${b[0]}</button>`).join('')}</div>`; pp.querySelectorAll('.ml-pb button').forEach((b) => b.onclick = () => { sfx.play('click'); pp.className = 'ml-pop'; btns[+b.dataset.i][1](); }); };
    const load = () => { locked = false; sel = -1; const q = Q[k]; live = q.opts.map((_, i) => i); body.querySelectorAll('.ml-lad li').forEach((li) => { const i = +li.dataset.i; li.classList.toggle('cur', i === k); li.classList.toggle('done', i < k); });
      body.querySelector('.ml-q span').innerHTML = q.q; type(body.querySelector('.ml-q span'));
      body.querySelectorAll('.ml-o').forEach((b, i) => { b.className = 'ml-o'; b.disabled = i >= q.opts.length; b.querySelector('span').innerHTML = q.opts[i] ? q.opts[i].t : ''; b.style.visibility = q.opts[i] ? '' : 'hidden'; });
      left = 30; const tb = body.querySelector('.ml-timer b'); tb.textContent = left; stop(); if (!fast()) timer = setInterval(() => { left--; tb.textContent = Math.max(0, left); body.querySelector('.ml-timer').classList.toggle('low', left <= 10); if (left <= 0) { stop(); timeUp(); } }, 1000);
      lifes(); bar(sc, `Question ${k + 1} for ${ksh(ladder[k])}. Choose your answer.`); };
    const won = (n) => (n < 0 ? '0' : ladder[n]); const safeWon = () => { let s = -1; safe.forEach((x) => { if (k > x) s = x; }); return won(s); };
    const choose = (i) => { if (locked || !live.includes(i)) return; sel = i; locked = true; stop(); lifes(); body.querySelectorAll('.ml-o')[i].classList.add('sel'); sfx.play('click');
      pop('Is that your <b>final answer</b>?', [['Yes', reveal], ['No', () => { body.querySelectorAll('.ml-o')[i].classList.remove('sel'); locked = false; lifes(); if (!fast()) timer = setInterval(() => { left--; body.querySelector('.ml-timer b').textContent = Math.max(0, left); if (left <= 0) { stop(); timeUp(); } }, 1000); }]]); };
    const reveal = () => { const q = Q[k], ok = q.opts[sel].ok, bs = body.querySelectorAll('.ml-o'), c = q.opts.findIndex((o) => o.ok); bs[sel].classList.remove('sel'); bs[c].classList.add('right'); if (!ok) bs[sel].classList.add('wrong'); sfx.play(ok ? 'cheer' : 'bad'); api.record(ok);
      later(() => { if (ok) { if (k + 1 >= N) return finish(N, `Congratulations! You answered every question and won <b>${ksh(ladder[N - 1])}</b>!`); pop(`Correct! You have won <b>${ksh(ladder[k])}</b>.<br>Do you want to continue or walk away?`, [['Continue', () => { k++; load(); }], ['Walk away', () => finish(k + 1, `You walked away with <b>${ksh(ladder[k])}</b>.`)]]); }
        else pop(`Sorry, that is the wrong answer. The right answer was <b>${'ABCD'[c]}: ${plain(q.opts[c].t)}</b>.<br>You leave with <b>${ksh(safeWon())}</b>.`, [['Play again', begin], ['Finish', () => finish(k, `You leave with <b>${ksh(safeWon())}</b>.`)]]); }, 1300); };
    const timeUp = () => { locked = true; lifes(); sfx.play('bad'); pop(`Time's up! You leave with <b>${ksh(k > 0 ? ladder[k - 1] : '0')}</b>.`, [['Play again', begin], ['Finish', () => finish(k, `Time ran out. You leave with <b>${ksh(k > 0 ? ladder[k - 1] : '0')}</b>.`)]]); };
    const life = (l) => { if (locked || used[l]) return; used[l] = true; sfx.play('click'); const q = Q[k], c = q.opts.findIndex((o) => o.ok), bs = body.querySelectorAll('.ml-o');
      if (l === 'half') { const wrongs = shuffle(q.opts.map((o, i) => i).filter((i) => i !== c)); const keep = wrongs[0]; wrongs.slice(1).forEach((i) => { bs[i].querySelector('span').innerHTML = ''; bs[i].querySelector('em').textContent = ''; bs[i].disabled = true; }); live = [c, keep]; }
      if (l === 'phone') pop(`Your friend says: "I think the answer is <b>${'ABCD'[c]}: ${plain(q.opts[c].t)}</b>. I am about ${70 + Math.floor(Math.random() * 25)}% sure."`, [['Thank you', () => {}]]);
      if (l === 'audience') { let rest = 100 - (50 + Math.floor(Math.random() * 30)); const st = q.opts.map((_, i) => 0); st[c] = 100 - rest; const others = live.filter((i) => i !== c); others.forEach((i, j) => { const v2 = j === others.length - 1 ? rest : Math.floor(Math.random() * rest); st[i] = v2; rest -= v2; });
        pop(`<div class="ml-poll">${st.map((s, i) => `<div><i style="height:${s * 1.2}px"></i><b>${s}%</b><span>${'ABCD'[i]}</span></div>`).join('')}</div>The audience voted.`, [['OK', () => {}]]); }
      lifes(); };
    const finish = (reached, text) => { finished = true; stop(); const win = reached / N >= PASS; body.querySelector('.ml-pop').className = 'ml-pop on end'; body.querySelector('.ml-pop').innerHTML = `<div class="ml-pin"><h2>${win ? 'Well done!' : 'Game over'}</h2>${text}</div><div class="ml-pb"><button>Play again</button></div>`;
      body.querySelector('.ml-pop button').onclick = () => { sfx.play('click'); begin(); }; api.record(win); sfx.play(win ? 'cheer' : 'bad'); api.unlock(); bar(sc, 'Click on Next to continue.', true); };
    intro();
    window.__mil = { run() { const lp = () => { if (finished) return; const pn = sc.querySelector('.ml-playnow'); const yes = sc.querySelector('.ml-pop.on .ml-pb button'); if (pn) pn.click(); else if (yes) yes.click(); else if (!locked) { body.querySelectorAll('.ml-o')[Q[k].opts.findIndex((o) => o.ok)].click(); } setTimeout(lp, 40); }; lp(); }, get done() { return finished; } };
    return p.bonus ? {} : { gate: true };
  };

  // =============== TOWER OF KNOWLEDGE ===============
  // The open-source tower_game (iamkun / BMQB, MIT, app/tower/) runs in a frame next to the module's questions: a right answer unlocks one block drop.
  kinds.towergame = (p, v, api) => {
    const sc = el('div', 'scene fz tw2'); v.append(sc); const fr = document.createElement('iframe'); fr.src = 'tower/index.html'; fr.className = 'tw-frame'; fr.title = 'Tower of Knowledge'; sc.append(fr);
    let finished = false, won = false;
    const on = (e) => { if (!fr.isConnected) { window.removeEventListener('message', on); return; } if (e.source !== fr.contentWindow) return; const d = e.data || {}; if (d.type !== 'tower') return;
      if (d.ev === 'ready') fr.contentWindow.postMessage({ type: 'init', questions: (function fmt(o) { return typeof o === 'string' ? (window.ictlUni ? window.ictlUni(o) : o) : Array.isArray(o) ? o.map(fmt) : (o && typeof o === 'object') ? Object.fromEntries(Object.entries(o).map(([k, v]) => [k, fmt(v)])) : o; })(p.questions), pass: p.pass || 6, sound: !sfx.muted }, '*');
      else if (d.ev === 'pass' && !won) { won = true; api.record(true); sfx.play('cheer'); api.unlock(); bar(sc, 'Module game passed. Click on Next to continue.', true); }
      else if (d.ev === 'over') { finished = true; if (!won) pass(api, sc, false); } };
    window.addEventListener('message', on); bar(sc, 'Answer the question, then drop the block. Build 6 floors to pass.');
    window.__tower = { run() { const lp = () => { const w = fr.contentWindow; if (finished || won) return; if (w && w.__tw) { if (!w.__tw.running) { w.__tw.running = true; w.__tw.auto(); } } setTimeout(lp, 100); }; lp(); }, get done() { return finished || won; }, get frame() { return fr; } };
    return { gate: true };
  };

  // the game room: one card per game, each with its Fusion picture; finishing any game with 60% passes the module game
  kinds.gamehub = (p, v, api) => {
    const room = el('div', 'scene fz gr2'); v.append(room);
    const menu = () => { v.querySelectorAll(':scope > .gm-game').forEach((n) => n.remove()); room.style.display = '';
      room.innerHTML = `<div class="gr-title">Module game</div><p class="gr-sub">Choose a game. Every game uses this module's questions. Score 60% or more in any game to pass.</p><div class="gr-cards">${p.games.map((g, i) => `<button data-i="${i}" class="gr-card g-${g.id}"><span class="pic"><img src="${g.pic}" alt=""></span><b>${esc(g.name)}</b><em>${esc(g.blurb)}</em><span class="go">Play</span></button>`).join('')}</div>`;
      room.querySelectorAll('.gr-card').forEach((b) => b.onclick = () => open(p.games[+b.dataset.i])); bar(room, 'Choose a game to play.'); };
    let passed = false; const sub = { ...api, unlock() { passed = true; api.unlock(); } };
    const open = (g) => { sfx.play('click'); room.style.display = 'none'; const wrap = el('div', 'gm-game'); v.append(wrap); const back = el('button', 'gm-back', 'All games'); back.onclick = () => { ['__tree', '__buzz', '__hang', '__mil', '__tower'].forEach((n) => delete window[n]); menu(); }; wrap.append(back); kinds[g.id](g.page, wrap, sub); };
    menu(); window.__room = { open: (i) => open(p.games[i]), get games() { return p.games.length; }, get passed() { return passed; } };
    return { gate: true };
  };

  // =============== where the games are played ===============
  // the module game room: Fusion's three module games, all with the module's own questions
  const bank = (mod, n) => (window.__gbank ? window.__gbank(mod, n) : []);
  const tf = (all) => all.map((q, i) => { if (q.opts.length === 2 && /^(true|false)$/i.test(plain(q.opts[0].t))) return { q: q.q, ok: q.opts.find((o) => o.ok).t.toLowerCase() === 'true' };
    const right = q.opts.find((o) => o.ok), wrongs = q.opts.filter((o) => !o.ok), showRight = i % 2 === 0 || !wrongs.length, o = showRight ? right : wrongs[i % wrongs.length];
    return { q: `${q.q}<div class="bz-claim">Answer: <b>${o.t}</b></div>`, ok: showRight }; });
  const GAMES = [{ id: 'hangman', name: "Hangman's adventures", blurb: 'Fill the blanks before Hangman gets into trouble.', pic: F('hang', 'happy') },
    { id: 'buzzer', name: 'Win all 10 prizes', blurb: 'Hit TRUE or FALSE on the buzzers before the time is up.', pic: F('buzz', 'buzzer') },
    { id: 'treegame', name: 'Plant trees, cut CO2', blurb: 'Every right answer plants a tree on the island.', pic: F('tree', 'tree1') },
    { id: 'towergame', name: 'Tower of Knowledge', blurb: 'A right answer unlocks a block. Drop it on the tower and build 6 floors.', pic: 'tower/assets/block.png' }];
  const prev = playGame; playGame = function (mod, item, strip, done) {
    const all = bank(mod, 10); if (all.length < 4) return prev(mod, item, strip, done);
    const words = bank(mod, 60).filter((q) => { const a = q.opts.find((o) => o.ok); return a && q.opts.length >= 3 && /^[A-Za-z][A-Za-z '\-]{2,20}$/.test(plain(a.t).trim()) && /[^AEIOU\s'\-]/i.test(plain(a.t)); }).slice(0, 8).map((q) => ({ q: q.q, a: plain(q.opts.find((o) => o.ok).t).trim() }));
    const games = [];
    if (words.length >= 4) games.push({ ...GAMES[0], page: { type: 'hangman', words } });
    games.push({ ...GAMES[1], page: { type: 'buzzer', questions: tf(shuffle(all)) } }, { ...GAMES[2], page: { type: 'treegame', questions: all } }, { ...GAMES[3], page: { type: 'towergame', questions: bank(mod, 40), pass: 6 } });
    return playLesson(mod, { pages: [{ type: 'gamehub', games }] }, strip, done);
  };
  // Who wants to be a millionaire? follows the module assessment (as in Fusion, where it sits in the quiz section). It is a bonus round: it does not change the assessment result.
  const prevAssess = window.playAssessment; window.playAssessment = playAssessment = (mod, item, strip, done) => prevAssess(mod, item, strip, (res) => {
    const mc = bank(mod, 60).filter((q) => q.opts.length >= 3), qs = (mc.length >= 8 ? mc : bank(mod, 60)).slice(0, 15);
    if (qs.length < 5) return done(res);
    playLesson(mod, { pages: [{ type: 'millionaire', questions: qs, bonus: true }] }, strip + ' | Who wants to be a millionaire?', () => done(res));
  });
})();
