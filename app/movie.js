// movie.js: silent "Play" mode for the notes cards. The cards advance by themselves (text types in, pictures pop in, diagrams draw themselves,
// labels light up when the text mentions them), paced by how much there is to read. No sound.
// Pause with the button, Space, or by pressing Next / Back yourself. The scrub bar jumps to any step; tapping a picture zooms it.
(function () {
  const $ = (s) => document.querySelector(s);
  let playing = false, timer = null, lastCard = '', lastStep = -1;
  const webCards = new WeakMap();
  const view = () => $('#view');
  const kit = () => view() && view().querySelector('.scene.kit');
  const atEnd = () => parseInt(($('#fill') || { style: {} }).style.width || '0', 10) >= 100;
  const readMs = () => { const t = kit() && kit().querySelector('.kp-text'); const n = t ? t.textContent.length : 40; return Math.max(2800, 1600 + n * 55); };
  function setBtn() { const b = $('.mv-btn'); if (b) { b.textContent = playing ? '❚❚ Pause' : '▶ Play'; b.classList.toggle('on', playing); } }
  function stop() { playing = false; clearTimeout(timer); timer = null; setBtn(); document.body.classList.remove('mv-play'); const k = kit(); if (k) k.querySelectorAll('.mv-seg.cur u').forEach((i) => { i.style.animation = 'none'; }); }
  function schedule() {
    clearTimeout(timer); if (!playing) return;
    const ms = readMs(), cur = kit() && kit().querySelector('.mv-seg.cur u');
    if (cur) { cur.style.animation = 'none'; void cur.offsetWidth; cur.style.animation = 'mvfill ' + (ms + 400) / 1000 + 's linear forwards'; }
    timer = setTimeout(function step() {
      if (!playing) return;
      if (!kit() || $('#next').disabled) return stop();           // left the notes cards, or a card that needs an answer
      if (kit().querySelector('.kp-caret')) { timer = setTimeout(step, 400); return; }   // still typing
      const kk = window.__kit, last = kk && kk.k === kk.steps - 1;
      if (last && atEnd()) return stop();                          // end of the lesson: stay on the last card
      $('#next').click(); setTimeout(schedule, 450);
    }, ms + 400);
  }
  // pictures pop in one after another; a diagram draws itself with a left-to-right wipe
  function popPics(k) {
    k.querySelectorAll('.kp-area .kp-item:not(.is-char), .kpw-dia').forEach((f, i) => {
      f.classList.remove('mv-pop', 'mv-draw'); void f.offsetWidth; f.style.setProperty('--mvd', (i * 0.12) + 's');
      const im = f.querySelector('img'); f.classList.add(im && /x_d_/.test(im.getAttribute('src') || '') || f.classList.contains('kpw-dia') ? 'mv-draw' : 'mv-pop');
    });
  }
  // a label lights up when the current line of text mentions it
  function lightLabels(k) {
    const t = ((k.querySelector('.kp-text') || {}).textContent || '').toLowerCase();
    k.querySelectorAll('.kp-item figcaption').forEach((c) => {
      const words = c.textContent.toLowerCase().split(/[^a-zÀ-ɏ؀-ۿ一-鿿]+/).filter((w) => w.length >= 4);
      const hit = words.some((w) => t.includes(w.length > 5 ? w.slice(0, w.length - 1) : w));
      c.classList.toggle('mv-hit', hit);
    });
  }
  function scrub(k) {
    const kk = window.__kit; if (!kk || !kk.go) return;
    let s = k.querySelector('.mv-scrub');
    if (!s || s.children.length !== kk.steps) {
      if (s) s.remove(); s = document.createElement('div'); s.className = 'mv-scrub'; s.title = 'Click a part of the bar to jump to that step';
      for (let i = 0; i < kk.steps; i++) { const g = document.createElement('b'); g.className = 'mv-seg'; g.innerHTML = '<i><u></u></i>'; g.onclick = (e) => { e.stopPropagation(); kk.go(i); if (playing) setTimeout(schedule, 450); }; s.append(g); }
      k.append(s);
    }
    [...s.children].forEach((g, i) => { g.classList.toggle('cur', i === kk.k); g.classList.toggle('done', i < kk.k); });
  }
  function zoomHandler(e) {
    const f = e.target.closest('.kp-area .kp-item:not(.is-char)'); const k = kit(); if (!k) return;
    const was = k.querySelector('.kp-item.mv-zoom'); if (was) was.classList.remove('mv-zoom');
    k.classList.toggle('mv-zoomed', false);
    if (!f || f === was) return;
    if (playing) { stop(); }
    f.classList.add('mv-zoom'); k.classList.add('mv-zoomed');
  }
  function tick() {
    const k = kit(), btn = $('.mv-btn');
    if (!k) { if (btn) btn.remove(); if (playing) stop(); lastCard = ''; return; }
    // JSS notes use Back/Next; never attach the old movie playback button.
    if (/\/grade[789]\//.test(window.ictl?.ctx?.subject?.base || '')) {
      if (playing) stop();
      if (btn) btn.remove();
      return;
    }
    // Grade 8 mathematics uses self-paced web transitions, not timed movie playback.
    if (window.ictl?.ctx?.subject?.id === 'math8') {
      if (playing) stop();
      if (btn) btn.remove();
      k.classList.add('web-notes');
      k.classList.toggle('text-notes', !!k.querySelector('.kp-pad') && !k.querySelector('.kp-work, .kp-area .kp-item:not(.is-char)'));
      const text = k.querySelector('.kp-text'), step = window.__kit?.k;
      const previous = webCards.get(k);
      if (!previous || previous.text !== text || previous.step !== step) {
        k.querySelectorAll('.kpw-steps li').forEach((li, i) => li.style.setProperty('--note-delay', Math.min(i, 5) * 70 + 'ms'));
        popPics(k); lightLabels(k);
        webCards.set(k, { text, step });
      }
      if (!k.dataset.mv) { k.dataset.mv = 1; k.addEventListener('click', zoomHandler); }
      scrub(k);
      return;
    }
    if (!btn) {
      const b = document.createElement('button'); b.className = 'mv-btn'; b.type = 'button'; b.onclick = () => { playing = !playing; setBtn(); document.body.classList.toggle('mv-play', playing); if (playing) schedule(); else stop(); };
      view().append(b); setBtn(); document.body.classList.toggle('mv-play', playing);
    }
    if (!k.dataset.mv) { k.dataset.mv = 1; k.addEventListener('click', zoomHandler); }
    const card = (k.querySelector('.kp-band span') || {}).textContent || '', st = window.__kit ? window.__kit.k : -1;
    if (card !== lastCard) { lastCard = card; lastStep = -1; k.classList.remove('mv-in'); void k.offsetWidth; k.classList.add('mv-in'); popPics(k); }
    if (st !== lastStep) { lastStep = st; lightLabels(k); scrub(k); if (playing) schedule(); }
    else if (!k.querySelector('.mv-scrub')) scrub(k);
  }
  setInterval(tick, 250);
  ['#next', '#back'].forEach((s) => { const e = $(s); if (e) e.addEventListener('click', (ev) => { if (ev.isTrusted && playing) stop(); }); });
  document.addEventListener('keydown', (e) => { if (e.code === 'Space' && kit() && !kit().classList.contains('web-notes') && !/INPUT|TEXTAREA|BUTTON/.test(e.target.tagName)) { e.preventDefault(); const b = $('.mv-btn'); if (b) b.click(); } });
})();
