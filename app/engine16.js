// engine16.js: Fusion-style GAME. Pattern copied from Fusion's activities: watch a short demo first, then try it yourself, with a guide character reacting
// to every answer, a score, a streak and stars at the end.
//  { type:'fgame', title, guide:'g_teen', time:9, demo:{round}, rounds:[{ job:'Drive a nail into a plank', img:'nail', ok:'hammer', opts:[{id,img,label}], good?, bad? }] }
// Module games use it too: module.game = { fusion:{...fgame page...} } (see the playGame wrapper at the bottom).
(function () {
  // timers belong to the page: once the scene has left the page they stop, so no beeps or time-up sounds carry on after leaving
  const sceneOn = () => !!document.querySelector('.scene');
  const setInterval = (f, ms) => { const id = window.setInterval(() => { if (!sceneOn()) { window.clearInterval(id); return; } f(); }, ms); return id; };
  const setTimeout = (f, ms) => window.setTimeout(() => { if (sceneOn()) f(); }, ms);
  const ring = (src, size) => `<div class="fb" style="width:${size}px;height:${size}px"><img src="${ART.cut(src)}" alt="" draggable="false"></div>`;
  kinds.fgame = (p, v, api) => {
    const sc = el('div', 'scene fsn fgm'); v.append(sc); const R = p.rounds, N = R.length, T = p.time || 9, fast = () => !!window.ictlFast, D = p.demo || R[0];
    let mode = 'intro', k = -1, score = 0, streak = 0, best = 0, right = 0, locked = true, timer = null, left = T, finished = false;
    sc.append(el('div', 'fsn-title', p.title));
    const hud = el('div', 'fgm-hud', `<span class="sc">Score <b>0</b></span><span class="st">Streak <b>0</b></span><span class="rd">Round <b>0</b>/${N}</span>`); sc.append(hud);
    sc.append(el('div', 'fsn-guide l', `<img class="fguide" src="${ART.cut(p.guide)}" style="height:${p.gh || 330}px" alt="" draggable="false">`));
    const bub = el('div', 'fsn-bubble l fgm-bub', '<span></span>'); sc.append(bub);
    const job = el('div', 'fgm-job', ''), tbar = el('div', 'fgm-time off', '<i></i>'), shelf = el('div', 'fgm-shelf'), bottom = el('div', 'fsn-bar', '<span></span>'), btn = el('button', 'fgm-go', 'Watch the demo ▶');
    sc.append(job, tbar, shelf, bottom, btn);
    const say = (t) => { bub.querySelector('span').innerHTML = t; bub.classList.remove('on'); void bub.offsetWidth; bub.classList.add('on'); };
    const msg = (t) => { bottom.classList.remove('ready'); bottom.innerHTML = `<span>${t}</span>`; };
    const hudSet = () => { hud.querySelector('.sc b').textContent = score; hud.querySelector('.st b').textContent = streak; hud.querySelector('.rd b').textContent = mode === 'play' ? k + 1 : 0; };
    const stop = () => { clearInterval(timer); timer = null; };
    const round = (r, isDemo) => { job.innerHTML = `${ring(r.img, 104)}<div class="fgm-q">${r.job}</div>`; job.classList.remove('in'); void job.offsetWidth; job.classList.add('in'); shelf.innerHTML = ''; left = T; tbar.firstChild.style.width = '100%'; tbar.classList.toggle('off', isDemo || fast());
      r.opts.forEach((o) => { const b = el('button', 'fsn-choice fgm-opt', `${ring(o.img, 92)}<div class="fbl">${esc(o.label)}</div>`); b.dataset.id = o.id; b.onclick = () => answer(r, o.id, isDemo); shelf.append(b); }); locked = isDemo; hudSet(); };
    const label = (r, id) => (r.opts.find((o) => o.id === id) || {}).label;
    const answer = (r, id, isDemo) => { if (locked && !isDemo) return; if (finished) return; locked = true; stop(); const ok = id === r.ok;
      [...shelf.children].forEach((n) => { if (n.dataset.id === id && ok) { n.classList.add('right'); n.insertAdjacentHTML('beforeend', '<em class="tick">✔</em>'); } else if (n.dataset.id === id) n.classList.add('wrong'); if (!ok && n.dataset.id === r.ok) n.classList.add('right'); });
      if (ok) { sfx.play('cheer'); if (!isDemo) { right++; streak++; best = Math.max(best, streak); score += 10 + Math.max(0, Math.round(left)) + (streak > 2 ? 5 : 0); } say(isDemo ? 'See? The <b>' + label(r, r.ok) + '</b> is right for this job.' : (r.good || ['Excellent!', 'Spot on!', 'Great choice!', 'You know your tools!'][k % 4])); }
      else { sfx.play('bad'); streak = 0; say(id === '__time__' ? 'Time is up! The <b>' + label(r, r.ok) + '</b> was right.' : (r.bad || 'Not this one. The <b>' + label(r, r.ok) + '</b> is the right tool.')); }
      hudSet(); setTimeout(isDemo ? ready : nextRound, fast() ? 50 : (ok ? 1500 : 2700)); };
    const demo = () => { mode = 'demo'; btn.classList.add('gone'); msg('Watch the demo.'); say('<b>Demo:</b> ' + (p.demoSay || 'watch which tool fits the job.')); round(D, true); setTimeout(() => answer(D, D.ok, true), fast() ? 40 : 2400); };
    const ready = () => { mode = 'ready'; shelf.innerHTML = ''; job.innerHTML = ''; tbar.classList.add('off'); say('<b>Your turn!</b> Pick the right tool before the time runs out.'); msg('Choose the right tool for each job.'); btn.textContent = 'Start ▶'; btn.classList.remove('gone'); };
    const nextRound = () => { k++; if (k >= N) return end(); mode = 'play'; round(R[k], false); say(R[k].say || 'Which tool fits this job? Be quick!');
      if (!fast()) timer = setInterval(() => { left -= 0.1; tbar.firstChild.style.width = Math.max(0, left / T * 100) + '%'; if (left <= 0) { stop(); answer(R[k], '__time__', false); } }, 100); };
    const end = () => { finished = true; stop(); const pct = Math.round(100 * right / N), stars = pct >= 90 ? 3 : pct >= 70 ? 2 : pct >= 40 ? 1 : 0; shelf.innerHTML = ''; job.innerHTML = ''; tbar.classList.add('off');
      sc.append(el('div', 'fgm-result', `<h2>${pct >= 70 ? 'Well done!' : 'Good try!'}</h2><div class="stars">${[1, 2, 3].map((i) => `<i class="${i <= stars ? 'on' : ''}">★</i>`).join('')}</div><p>You chose <b>${right}</b> of <b>${N}</b> correctly.<br>Score <b>${score}</b> · Best streak <b>${best}</b></p>`));
      say(pct >= 70 ? 'Brilliant! You really know your tools.' : 'Practise again to improve your score.'); bottom.innerHTML = '<span>Click on next to proceed</span>'; bottom.classList.add('ready'); api.record(pct >= 70); sfx.play('cheer'); api.unlock(); };
    btn.onclick = () => { sfx.play('click'); if (mode === 'intro') demo(); else if (mode === 'ready') { btn.classList.add('gone'); k = -1; score = streak = best = right = 0; nextRound(); } };
    msg('Watch the demo first, then it is your turn.'); say('Hi! <b>Match each job to the right tool.</b> First watch a demo.');
    window.__fgame = { run() { const loop = () => { if (finished) return; if (mode === 'intro' || mode === 'ready') btn.click(); else if (mode === 'play' && !locked) { const b = [...shelf.children].find((n) => n.dataset.id === R[k].ok); b && b.click(); } setTimeout(loop, 80); }; loop(); }, get done() { return finished; } };
    return { gate: true };
  };
  const base = playGame; playGame = function (mod, item, strip, done) { if (item.fusion) return playLesson(mod, { pages: [item.fusion] }, strip, done); return base(mod, item, strip, done); };
})();
