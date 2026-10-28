// engine17.js: "embedded" Fusion-style scenes. Instead of floating badges, every page is a place: a workshop wall (pegboard, chalkboard, notices) and a bench.
// The guide stands BEHIND the bench (cut off by it), objects rest ON the bench with contact shadows and name plates, or hang on the pegboard.
// Overrides kinds.hub, kinds.story, kinds.sim and kinds.fgame from engine15/16 (same data format).
(function () {
  // timers belong to the page: once the scene has left the page they stop, so no beeps or time-up sounds carry on after leaving
  const sceneOn = () => !!document.querySelector('.scene');
  const setInterval = (f, ms) => { const id = window.setInterval(() => { if (!sceneOn()) { window.clearInterval(id); return; } f(); }, ms); return id; };
  const setTimeout = (f, ms) => window.setTimeout(() => { if (sceneOn()) f(); }, ms);
  const BENCH_Y = 372, W = 1014;                     // top edge of the bench surface; objects stand with their feet at BENCH_Y + 26
  const cut = (n) => ART.cut(n);
  const guidePic = (g) => (ART.has(g) ? ART.char(g, 'wave') : ART.cut(g));
  function scene(extraCls) {
    const sc = el('div', 'scene wb ' + (extraCls || '')); sc.innerHTML = '<div class="wb-wall"></div><div class="wb-peg"></div><div class="wb-benchtop"></div><div class="wb-benchfront"><i></i><i></i><i></i></div>'; return sc;
  }
  // an object resting on the bench: box of w x h, feet at the bench surface, plus a contact shadow and a name plate on the bench front
  function onBench(src, cx, w, h, label, cls) {
    const n = el('div', 'wb-obj ' + (cls || ''), `<div class="wb-sh"></div><img src="${cut(src)}" alt="" draggable="false">`); n.style.width = w + 'px'; n.style.height = h + 'px'; n.style.left = (cx - w / 2) + 'px'; n.style.top = (BENCH_Y + 30 - h) + 'px';
    let plate = null; if (label) { plate = el('div', 'wb-plate', esc(label)); plate.style.left = (cx - 60) + 'px'; plate.style.top = (BENCH_Y + 50) + 'px'; } return { n, plate };
  }
  const plank = (txt, cls) => el('div', 'wb-note ' + (cls || ''), txt);
  const tag = (t) => el('div', 'wb-title', t);
  const barEl = (msg) => el('div', 'fsn-bar', `<span>${esc(msg)}</span>`);

  // ---------------------------------------------------------------- HUB: a pegboard wall; each play button opens a shelf of tools that hang on hooks
  kinds.hub = (p, v, api) => {
    const sc = scene('hubwall'); v.append(sc); const N = p.spokes.length, seen = new Set(); let done = false, fast = () => !!window.ictlFast;
    sc.append(tag(p.title)); const gw = Math.floor((W - 56 - (N - 1) * 14) / N), gy = 80, gh = 222; const note = plank('', 'wb-strip'); note.style.top = '312px'; note.style.left = '196px'; note.style.maxHeight = '56px';
    const bottom = barEl('Click each play button to explore. Every shelf must be opened.');
    const c = onBench(p.centre.img, 100, 130, 78, p.centre.label); sc.append(c.n); c.plate && sc.append(c.plate);
    p.spokes.forEach((s, i) => { const x0 = 28 + i * (gw + 14), g = el('div', 'wb-shelf', `<div class="wb-shelf-t">${esc(s.label)}</div>`); g.style.left = x0 + 'px'; g.style.top = gy + 'px'; g.style.width = gw + 'px'; g.style.height = gh + 'px'; sc.append(g);
      const btn = el('button', 'wb-play', '<i>▶</i>'); btn.style.left = (x0 + gw / 2) + 'px'; btn.style.top = (gy + gh / 2 + 6) + 'px'; sc.append(btn);
      btn.onclick = () => { if (btn.dataset.o) return; btn.dataset.o = 1; sfx.play('click'); btn.classList.add('gone'); g.classList.add('open'); const k = s.kids || [], cols = k.length > 2 ? 2 : 1, rows = Math.ceil(k.length / cols);
        k.forEach((kid, j) => setTimeout(() => { const r = Math.floor(j / cols), cc = j % cols, cx = x0 + gw * (cols === 1 ? 0.5 : (0.27 + cc * 0.46)), cy = gy + 40 + (gh - 46) * ((r + 0.5) / rows);
          const hook = el('div', 'wb-hung', `<i class="hook"></i><img src="${cut(kid.img)}" alt="" draggable="false"><b>${esc(kid.label)}</b>`); hook.style.left = cx + 'px'; hook.style.top = cy + 'px'; hook.style.setProperty('--w', Math.min(gw / (cols === 1 ? 1.5 : 2.3), 112) + 'px'); hook.style.setProperty('--h', Math.min((gh - 60) / rows - 24, 96) + 'px'); sc.append(hook); sfx.play('click'); }, fast() ? 10 : 140 + j * 200));
        note.innerHTML = `<b>${esc(s.label)}.</b> ${s.text || ''}`; note.classList.add('on'); seen.add(i);
        if (seen.size === N && !done) { done = true; setTimeout(() => { api.record(true); sfx.play('cheer'); bottom.innerHTML = '<span>Click on next to proceed</span>'; bottom.classList.add('ready'); api.unlock(); }, fast() ? 20 : 900 + 600); } };
    });
    sc.append(note, bottom);
    window.__hub = { click: () => [...sc.querySelectorAll('.wb-play')].forEach((n) => n.click()), get done() { return done; } };
    return { gate: true };
  };

  // ---------------------------------------------------------------- STORY: the guide stands behind the bench; objects arrive on the bench
  kinds.story = (p, v, api) => {
    const sc = scene('storywall'); v.append(sc); const fast = () => !!window.ictlFast, B = p.beats.length; sc.append(tag(p.title || ''));
    const guide = el('div', 'wb-guide', `<img src="${guidePic(p.guide)}" alt="" draggable="false">`); sc.append(guide);
    const bub = el('div', 'fsn-bubble l wb-bub', '<span></span>'); sc.append(bub);
    const items = []; const slotStep = (n) => Math.min(128, 660 / Math.max(n, 1)), slotX = (n, i) => { const st = slotStep(n); return 322 + st / 2 + i * st; };
    const bottom = barEl(''); const ctrl = el('div', 'vbar2 wb-ctrl', '<button class="vb-play">⏸</button><button class="vb-re">↻</button><div class="vb-track"><i></i></div><span class="vb-note">Playing</span>');
    const total = p.beats.reduce((a, b) => a + (b.pics ? b.pics.length : 0), 0); sc.append(ctrl, bottom);
    const fill = ctrl.querySelector('.vb-track i'), pb = ctrl.querySelector('.vb-play'), note = ctrl.querySelector('.vb-note'); let k = -1, timer = null, paused = false, finished = false, sum = null, placed = 0;
    const say = (t) => { const s = bub.querySelector('span'); s.innerHTML = t; bub.classList.remove('on'); void bub.offsetWidth; bub.classList.add('on'); s.dataset.typed = ''; if (!fast()) quickType(s, 2.2); };
    const place = (pics) => pics.forEach((it) => { const st = slotStep(total), cx = slotX(total, placed++), o = onBench(it.img, cx, Math.max(60, st - 8), Math.min(96, st), it.label, 'drop'); if (o.plate) { o.plate.style.width = (st - 4) + 'px'; o.plate.style.left = (cx - (st - 4) / 2) + 'px'; o.plate.style.fontSize = st < 90 ? '11px' : ''; } sc.insertBefore(o.n, ctrl); o.plate && sc.insertBefore(o.plate, ctrl); items.push(o.n, o.plate); });
    const finish = () => { finished = true; clearTimeout(timer); pb.disabled = true; pb.textContent = '▶'; note.textContent = 'Done'; fill.style.width = '100%'; bottom.innerHTML = '<span>Click on next to proceed</span>'; bottom.classList.add('ready'); api.record(true); api.unlock();
      if (p.bullets) setTimeout(() => { if (sum) return; sum = el('div', 'card psummary dsum', `<div class="head"><i></i><i></i><i></i></div><div class="body"><h3>${p.title}</h3><ul>${p.bullets.map((b) => `<li>${b}</li>`).join('')}</ul></div>`); fitCls(sum, p.bullets.join(' ').length); sc.append(sum); }, fast() ? 30 : 1600); };
    const step = () => { if (paused || finished) return; k++; if (k >= B) return finish(); const bt = p.beats[k]; say(bt.say || ''); if (bt.pics) place(bt.pics); fill.style.width = Math.round((k + 1) / B * 100) + '%'; sfx.play('click'); timer = setTimeout(step, fast() ? 120 : 1900 + (bt.say || '').length * 42); };
    const start = () => { clearTimeout(timer); k = -1; paused = false; finished = false; placed = 0; items.forEach((n) => n && n.remove()); items.length = 0; if (sum) { sum.remove(); sum = null; } pb.disabled = false; pb.textContent = '⏸'; note.textContent = 'Playing'; bub.classList.remove('on'); bottom.classList.remove('ready'); bottom.innerHTML = '<span></span>'; timer = setTimeout(step, 500); };
    pb.onclick = () => { if (finished) return; paused = !paused; pb.textContent = paused ? '▶' : '⏸'; note.textContent = paused ? 'Paused' : 'Playing'; if (paused) clearTimeout(timer); else { k = Math.max(-1, k - 1); step(); } };
    ctrl.querySelector('.vb-re').onclick = start; start();
    return { advance: () => { if (!finished) { clearTimeout(timer); items.forEach((n) => n && n.remove()); items.length = 0; placed = 0; p.beats.forEach((b) => b.pics && place(b.pics)); say(p.beats[B - 1].say || ''); finish(); return true; } return false; } };
  };

  // ---------------------------------------------------------------- SIM: the tools lie on the bench; the job is written on the chalkboard
  kinds.sim = (p, v, api) => {
    const sc = scene('simwall'); v.append(sc); const S = p.steps.length; let k = 0, tries = 0, finished = false, locked = false; sc.append(tag(p.title));
    const board = el('div', 'wb-chalk', '<div class="q"></div>'); sc.append(board); const dots = el('div', 'fsn-steps', p.steps.map(() => '<i></i>').join('')); sc.append(dots);
    const noteEl = plank('', 'wb-strip'); noteEl.style.top = '200px'; const nxt = el('button', 'wb-next', 'Next step ▶'); const bottom = barEl('Click the correct tool on the bench.'); const holder = el('div', 'wb-holder'); sc.append(holder, noteEl, nxt, bottom);
    const show = () => { locked = false; const s = p.steps[k]; board.querySelector('.q').innerHTML = `<span class="n">Step ${k + 1} of ${S}</span>${s.q}`; noteEl.classList.remove('on', 'bad'); nxt.classList.remove('on'); holder.innerHTML = '';
      [...dots.children].forEach((d, i) => { d.classList.toggle('done', i < k); d.classList.toggle('cur', i === k); });
      const n = s.choices.length; s.choices.forEach((c, i) => { const cx = 330 + (W - 360) * ((i + 0.5) / n), o = onBench(c.img, cx, 130, 110, c.label, 'pick'); const hit = el('button', 'wb-hit'); hit.style.left = (cx - 70) + 'px'; hit.style.top = (BENCH_Y - 100) + 'px'; hit.style.width = '140px'; hit.style.height = '186px'; holder.append(o.n, o.plate, hit);
        hit.onclick = () => { if (locked) return; sfx.play('click');
          if (c.ok) { locked = true; o.n.classList.add('right'); o.n.insertAdjacentHTML('beforeend', '<em class="tick">✔</em>'); noteEl.innerHTML = s.explain || ''; noteEl.classList.add('on'); sfx.play('cheer'); nxt.textContent = k === S - 1 ? 'Finish ✓' : 'Next step ▶'; nxt.classList.add('on'); }
          else { tries++; o.n.classList.add('wrong'); sfx.play('bad'); setTimeout(() => o.n.classList.remove('wrong'), 600); noteEl.innerHTML = c.msg || 'Not quite. Look at the job again and try another tool.'; noteEl.classList.add('on', 'bad'); } }; }); };
    nxt.onclick = () => { if (k === S - 1) { if (!finished) { finished = true; nxt.classList.remove('on'); bottom.innerHTML = '<span>Click on next to proceed</span>'; bottom.classList.add('ready'); api.record(tries <= 2); [...dots.children].forEach((d) => d.classList.add('done')); api.unlock(); } return; } k++; show(); };
    window.__sim = { step: () => { const s = p.steps[k]; const i = s.choices.findIndex((c) => !c.ok), j = s.choices.findIndex((c) => c.ok); const hs = holder.querySelectorAll('.wb-hit'); if (i >= 0) hs[i].click(); hs[j].click(); nxt.click(); }, get done() { return finished; }, get steps() { return S; } };
    show(); return { gate: true };
  };

  // ---------------------------------------------------------------- GAME: demo first, then timed rounds; the guide reacts from behind the bench
  kinds.fgame = (p, v, api) => {
    const sc = scene('gamewall'); v.append(sc); const R = p.rounds, N = R.length, T = p.time || 9, fast = () => !!window.ictlFast, D = p.demo || R[0];
    let mode = 'intro', k = -1, score = 0, streak = 0, best = 0, right = 0, locked = true, timer = null, left = T, finished = false; sc.append(tag(p.title));
    const hud = el('div', 'wb-hud', `<span class="sc">Score <b>0</b></span><span class="st">Streak <b>0</b></span><span class="rd">Round <b>0</b>/${N}</span>`); sc.append(hud);
    sc.append(el('div', 'wb-guide', `<img src="${guidePic(p.guide)}" alt="" draggable="false">`)); const bub = el('div', 'fsn-bubble l wb-bub', '<span></span>'); sc.append(bub);
    const job = el('div', 'wb-job', ''), tbar = el('div', 'wb-time off', '<i></i>'), holder = el('div', 'wb-holder'), bottom = barEl(''), btn = el('button', 'fgm-go', 'Watch the demo ▶'); sc.append(job, tbar, holder, bottom, btn);
    const say = (t) => { bub.querySelector('span').innerHTML = t; bub.classList.remove('on'); void bub.offsetWidth; bub.classList.add('on'); };
    const msg = (t) => { bottom.classList.remove('ready'); bottom.innerHTML = `<span>${t}</span>`; };
    const hudSet = () => { hud.querySelector('.sc b').textContent = score; hud.querySelector('.st b').textContent = streak; hud.querySelector('.rd b').textContent = mode === 'play' ? k + 1 : 0; };
    const stop = () => { clearInterval(timer); timer = null; }; const label = (r, id) => (r.opts.find((o) => o.id === id) || {}).label;
    const round = (r, isDemo) => { job.innerHTML = `<div class="pin"></div><img src="${cut(r.img)}" alt="" draggable="false"><div class="t">${r.job}</div>`; job.classList.remove('in'); void job.offsetWidth; job.classList.add('in'); holder.innerHTML = ''; left = T; tbar.firstChild.style.width = '100%'; tbar.classList.toggle('off', isDemo || fast());
      const n = r.opts.length; r.opts.forEach((o, i) => { const cx = 400 + (W - 440) * ((i + 0.5) / n), ob = onBench(o.img, cx, 128, 108, o.label, 'pick'); ob.n.dataset.id = o.id; const hit = el('button', 'wb-hit'); hit.style.left = (cx - 70) + 'px'; hit.style.top = (BENCH_Y - 100) + 'px'; hit.style.width = '140px'; hit.style.height = '186px'; hit.dataset.id = o.id; holder.append(ob.n, ob.plate, hit); hit.onclick = () => answer(r, o.id, isDemo); }); locked = isDemo; hudSet(); };
    const answer = (r, id, isDemo) => { if (locked && !isDemo) return; if (finished) return; locked = true; stop(); const ok = id === r.ok;
      [...holder.querySelectorAll('.wb-obj')].forEach((n) => { if (n.dataset.id === id && ok) { n.classList.add('right'); n.insertAdjacentHTML('beforeend', '<em class="tick">✔</em>'); } else if (n.dataset.id === id) n.classList.add('wrong'); if (!ok && n.dataset.id === r.ok) n.classList.add('right'); });
      if (ok) { sfx.play('cheer'); if (!isDemo) { right++; streak++; best = Math.max(best, streak); score += 10 + Math.max(0, Math.round(left)) + (streak > 2 ? 5 : 0); } say(isDemo ? 'See? The <b>' + label(r, r.ok) + '</b> is right for this job.' : (r.good || ['Excellent!', 'Spot on!', 'Great choice!', 'You know your tools!'][k % 4])); }
      else { sfx.play('bad'); streak = 0; say(id === '__time__' ? 'Time is up! The <b>' + label(r, r.ok) + '</b> was right.' : (r.bad || 'Not this one. The <b>' + label(r, r.ok) + '</b> is the right tool.')); }
      hudSet(); setTimeout(isDemo ? ready : nextRound, fast() ? 50 : (ok ? 1500 : 2700)); };
    const demo = () => { mode = 'demo'; btn.classList.add('gone'); msg('Watch the demo.'); say('<b>Demo:</b> ' + (p.demoSay || 'watch which tool fits the job.')); round(D, true); setTimeout(() => answer(D, D.ok, true), fast() ? 40 : 2400); };
    const ready = () => { mode = 'ready'; holder.innerHTML = ''; job.innerHTML = ''; tbar.classList.add('off'); say('<b>Your turn!</b> Pick the right tool before the time runs out.'); msg('Choose the right tool for each job.'); btn.textContent = 'Start ▶'; btn.classList.remove('gone'); };
    const nextRound = () => { k++; if (k >= N) return end(); mode = 'play'; round(R[k], false); say(R[k].say || 'Which tool fits this job? Be quick!');
      if (!fast()) timer = setInterval(() => { left -= 0.1; tbar.firstChild.style.width = Math.max(0, left / T * 100) + '%'; if (left <= 0) { stop(); answer(R[k], '__time__', false); } }, 100); };
    const end = () => { finished = true; stop(); const pct = Math.round(100 * right / N), stars = pct >= 90 ? 3 : pct >= 70 ? 2 : pct >= 40 ? 1 : 0; holder.innerHTML = ''; job.innerHTML = ''; tbar.classList.add('off');
      sc.append(el('div', 'fgm-result wb-result', `<h2>${pct >= 70 ? 'Well done!' : 'Good try!'}</h2><div class="stars">${[1, 2, 3].map((i) => `<i class="${i <= stars ? 'on' : ''}">★</i>`).join('')}</div><p>You chose <b>${right}</b> of <b>${N}</b> correctly.<br>Score <b>${score}</b> · Best streak <b>${best}</b></p>`));
      say(pct >= 70 ? 'Brilliant! You really know your tools.' : 'Practise again to improve your score.'); bottom.innerHTML = '<span>Click on next to proceed</span>'; bottom.classList.add('ready'); api.record(pct >= 70); sfx.play('cheer'); api.unlock(); };
    btn.onclick = () => { sfx.play('click'); if (mode === 'intro') demo(); else if (mode === 'ready') { btn.classList.add('gone'); k = -1; score = streak = best = right = 0; nextRound(); } };
    msg('Watch the demo first, then it is your turn.'); say('Hi! <b>Match each job to the right tool.</b> First watch a demo.');
    window.__fgame = { run() { const loop = () => { if (finished) return; if (mode === 'intro' || mode === 'ready') btn.click(); else if (mode === 'play' && !locked) { const b = [...holder.querySelectorAll('.wb-hit')].find((n) => n.dataset.id === R[k].ok); b && b.click(); } setTimeout(loop, 80); }; loop(); }, get done() { return finished; } };
    return { gate: true };
  };
})();
