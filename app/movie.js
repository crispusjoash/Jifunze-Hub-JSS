// movie.js: silent "Play" mode for the notes cards. The cards advance by themselves (text types in, pictures fade and drift, then the next
// line / card), paced by how much there is to read. No sound. Pause with the button, Space, or by pressing Next / Back yourself.
(function () {
  const $ = (s) => document.querySelector(s);
  let playing = false, timer = null, lastSig = '';
  const view = () => $('#view');
  const kit = () => view() && view().querySelector('.scene.kit');
  const atEnd = () => parseInt(($('#fill') || { style: {} }).style.width || '0', 10) >= 100;
  const readMs = () => { const t = kit() && kit().querySelector('.kp-text'); const n = t ? t.textContent.length : 40; return Math.max(2800, 1600 + n * 55); };
  function setBtn() { const b = $('.mv-btn'); if (b) { b.textContent = playing ? '❚❚ Pause' : '▶ Play'; b.classList.toggle('on', playing); } }
  function stop() { playing = false; clearTimeout(timer); timer = null; setBtn(); document.body.classList.remove('mv-play'); }
  function schedule() {
    clearTimeout(timer); if (!playing) return;
    timer = setTimeout(function step() {
      if (!playing) return;
      if (!kit() || $('#next').disabled) return stop();           // left the notes cards, or a card that needs an answer
      if (kit().querySelector('.kp-caret')) { timer = setTimeout(step, 400); return; }   // still typing
      const kk = window.__kit, last = kk && kk.k === kk.steps - 1;
      if (last && atEnd()) return stop();                          // end of the lesson: stay on the last card
      $('#next').click(); sigWait();
    }, readMs());
  }
  function sigWait() { setTimeout(schedule, 450); }
  function tick() {
    const k = kit(), btn = $('.mv-btn');
    if (!k) { if (btn) btn.remove(); if (playing) stop(); return; }
    if (!btn) {
      const b = document.createElement('button'); b.className = 'mv-btn'; b.type = 'button'; b.onclick = () => { playing = !playing; setBtn(); document.body.classList.toggle('mv-play', playing); if (playing) schedule(); else stop(); };
      view().append(b); setBtn(); document.body.classList.toggle('mv-play', playing);
    }
    const sig = (window.__kit ? window.__kit.k : '') + '|' + (k.querySelector('.kp-band span') || {}).textContent;
    if (sig !== lastSig) { lastSig = sig; k.classList.remove('mv-in'); void k.offsetWidth; k.classList.add('mv-in'); if (playing) schedule(); }
  }
  setInterval(tick, 300);
  ['#next', '#back'].forEach((s) => { const e = $(s); if (e) e.addEventListener('click', (ev) => { if (ev.isTrusted && playing) stop(); }); });
  document.addEventListener('keydown', (e) => { if (e.code === 'Space' && kit() && !/INPUT|TEXTAREA|BUTTON/.test(e.target.tagName)) { e.preventDefault(); const b = $('.mv-btn'); if (b) b.click(); } });
})();
