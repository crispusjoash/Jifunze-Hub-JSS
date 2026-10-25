// engine4.js: video-style text. Words appear one by one (optionally read aloud), notes pages get a play/pause/replay bar,
// every topic opens with an animated title card, and Next first completes any text that is still appearing.

// ---------- narration: pre-recorded clips (app/audio, made offline with Piper) matched to the text by a hash, with the browser voice as no fallback
const narr = (() => {
  const norm = (t) => t.replace(/\s+/g, ' ').trim(), fnv = (t) => { let h = 0x811c9dc5; for (const c of unescape(encodeURIComponent(t))) { h ^= c.charCodeAt(0); h = Math.imul(h, 0x01000193) >>> 0; } return h.toString(16).padStart(8, '0'); };
  let on = store.get('narrate', true), clips = {}, au = null; const ok = true;
  fetch('audio/manifest.json').then((r) => r.json()).then((m) => { clips = m; }).catch(() => {});
  return { get on() { return on && (!!window.__speakLog || Object.keys(clips).length > 0); }, get ok() { return ok; }, norm, fnv, has: (t) => !!clips[fnv(norm(t))],
    toggle() { on = !on; store.set('narrate', on); if (!on) this.stop(); $('#t-narr').classList.toggle('active', on); $('#t-narr').title = on ? 'Voice: on' : 'Voice: off'; },
    speak(text, onend) { text = norm(text); if (window.__speakLog) { window.__speakLog.push(text); setTimeout(() => onend && onend(), 0); return true; }
      if (!this.on || window.ictlFast) return false; const c = clips[fnv(text)]; if (!c) return false;
      try { this.stop(); au = new Audio('audio/' + c); au.onended = au.onerror = () => { au = null; onend && onend(); }; au.play().catch(() => { au = null; onend && onend(); }); return true; } catch (_) { return false; } },
    pause() { if (au) au.pause(); }, resume() { if (au) au.play().catch(() => {}); }, stop() { if (au) { au.onended = au.onerror = null; au.pause(); au = null; } } };
})();
{ const b = el('button', '', '🗣'); b.id = 't-narr'; b.title = 'Voice'; b.onclick = () => narr.toggle(); $('#t-snd').after(b); if (store.get('narrate', true)) b.classList.add('active'); }

// ---------- word reveal
function wordify(root) {
  const spans = [];
  (function walk(node) {
    [...node.childNodes].forEach((ch) => {
      if (ch.nodeType === 3) { const f = document.createDocumentFragment(); ch.textContent.split(/(\s+)/).forEach((t) => { if (!t) return; if (/^\s+$/.test(t)) f.append(t); else { const s = el('span', 'w'); s.textContent = t; spans.push(s); f.append(s); } }); ch.replaceWith(f); }
      else if (ch.nodeType === 1) walk(ch);
    });
  })(root);
  return spans;
}

// groups: [{ el, text }] revealed in order. Returns a controller.
function textPlayer(groups, { speed = 1, onDone, onProgress, narrate = true } = {}) {
  const gs = groups.map((g) => ({ el: g.el, text: g.text ?? g.el.textContent, spans: wordify(g.el) }));
  const total = gs.reduce((a, g) => a + g.spans.length, 0) || 1; let gi = 0, wi = 0, shown = 0, timer = null, paused = false, finished = false, speaking = false;
  const api = { get finished() { return finished; }, get paused() { return paused; } };
  const done = () => { finished = true; narr.stop(); onProgress && onProgress(1); onDone && onDone(); };
  const next = (ms) => { clearTimeout(timer); timer = setTimeout(step, ms / speed); };
  function step() {
    if (paused || finished) return; const g = gs[gi]; if (!g) return done();
    if (wi === 0) { g.el.classList.add('show'); if (narrate && narr.on) speaking = narr.speak(g.text, () => { speaking = false; }); }
    if (wi < g.spans.length) { const s = g.spans[wi++]; s.classList.add('on'); shown++; onProgress && onProgress(shown / total); next(65 + s.textContent.length * 15); }
    else if (speaking) { next(120); } else { gi++; wi = 0; next(g.spans.length > 4 ? 380 : 200); }
  }
  api.start = () => { paused = false; next(250); };
  api.pause = () => { paused = true; clearTimeout(timer); narr.pause(); };
  api.play = () => { if (!paused || finished) return; paused = false; narr.resume(); next(80); };
  api.skip = () => { clearTimeout(timer); gs.forEach((g) => { g.el.classList.add('show'); g.spans.forEach((s) => s.classList.add('on')); }); shown = total; if (!finished) done(); };
  api.replay = () => { clearTimeout(timer); narr.stop(); speaking = false; finished = false; paused = false; gi = wi = shown = 0; gs.forEach((g) => { g.el.classList.remove('show'); g.spans.forEach((s) => s.classList.remove('on')); }); onProgress && onProgress(0); next(250); };
  api.start(); return api;
}

// quick one-shot reveal for short texts (bubbles, prompts)
function quickType(elm, speed = 2.2) { if (!elm || elm.dataset.typed) return null; elm.dataset.typed = '1'; return textPlayer([{ el: elm }], { speed, narrate: false }); }
window.quickType = quickType;

// ---------- notes: card with word-by-word bullets, character talks while text plays, video bar
kinds.notes = (p, v, api) => {
  const sc = stage(p); v.append(sc); const who = p.char || 'zuri', a = actor(sc, who, 700, p.pose || 'wave', 260);
  const card = el('div', 'card', `<div class="head"><i></i><i></i><i></i></div><div class="body"><h3>${p.title}</h3><ul>${p.bullets.map((b) => `<li>${b}</li>`).join('')}</ul></div>
    <div class="vbar2"><button class="vb-play" title="Pause / play">⏸</button><button class="vb-re" title="Replay">↻</button><div class="vb-track"><i></i></div></div>`);
  const chars = p.bullets.join(' ').length + p.title.length; if (chars > 300) card.classList.add(chars > 520 ? 'tighter' : 'tight');  // long cards use a smaller font and a wider card so they fit
  sc.append(card); a.classList.add('talking');
  const groups = [{ el: card.querySelector('h3') }, ...[...card.querySelectorAll('li')].map((li) => ({ el: li }))]; const fill = card.querySelector('.vb-track i'), pb = card.querySelector('.vb-play');
  const pl = textPlayer(groups, { onProgress: (f) => { fill.style.width = Math.round(f * 100) + '%'; }, onDone: () => { a.classList.remove('talking'); pb.textContent = '▶'; } });
  pb.onclick = () => { if (pl.finished) return; if (pl.paused) { pl.play(); pb.textContent = '⏸'; a.classList.add('talking'); } else { pl.pause(); pb.textContent = '▶'; a.classList.remove('talking'); } };
  card.querySelector('.vb-re').onclick = () => { pl.replay(); pb.textContent = '⏸'; a.classList.add('talking'); };
  return { advance: () => { if (!pl.finished) { pl.skip(); return true; } return false; } };
};

// ---------- animated title card that opens every topic
kinds.title = (p, v, api) => {
  const sc = stage({ bg: p.bg || 'school' }); sc.classList.add('titlecard'); v.append(sc);
  const box = el('div', 'tbox', `<div class="tlabel">Topic ${p.n} of ${p.total}</div><h1>${p.heading}</h1><div class="tsub">${p.sub || ''}</div>${p.kiq ? `<div class="tkiq"><b>Key inquiry ${p.kiq.length > 1 ? 'questions' : 'question'}</b><ul>${p.kiq.map((q) => `<li>${q}</li>`).join('')}</ul></div>` : ''}`);
  sc.append(box); const a = actor(sc, p.char || 'amani', 800, 'wave', 250); a.classList.add('talking');
  const groups = [{ el: box.querySelector('h1') }, { el: box.querySelector('.tsub') }, ...[...box.querySelectorAll('.tkiq li')].map((li) => ({ el: li }))];
  const pl = textPlayer(groups, { speed: 1.1, onDone: () => a.classList.remove('talking') });
  return { advance: () => { if (!pl.finished) { pl.skip(); return true; } return false; } };
};

// ---------- scenes: speech bubbles type out; Next finishes the line first
const _scene = kinds.scene;
kinds.scene = (p, v, api) => {
  const r = _scene(p, v, api); const sc = v.querySelector('.scene'); let cur = null;
  const watch = () => { const b = sc.querySelector('.bubble'); if (b && !b.dataset.typed) cur = quickType(b, 1.6); };
  const obs = new MutationObserver(watch); obs.observe(sc, { childList: true }); watch();
  return { advance: () => { if (cur && !cur.finished) { cur.skip(); return true; } return r.advance(); } };
};

// ---------- activity prompts reveal quickly instead of appearing all at once
const _activity = activity;
window.activity = (p, v, title, hint) => { const r = _activity(p, v, title, hint); quickType(r.pn.querySelector('h2'), 2.6); const hp = r.pn.querySelector('p'); if (hp) quickType(hp, 3); return r; };

// ---------- every topic opens with a title card (the learning outcome, plus the module's key inquiry questions on the first topic)
const _runItem = runItem;
window.runItem = (mod, topic, item) => {
  if (topic && item.type === 'lesson' && topic.items[0] === item && !item._titled) {
    item._titled = true; const n = mod.topics.indexOf(topic) + 1;
    item.pages = [{ type: 'title', n, total: mod.topics.length, heading: topic.title, sub: 'By the end of this topic you will be able to do this.', kiq: n === 1 ? mod.kiq : null, bg: (item.pages[0] && item.pages[0].bg) || 'school', char: (item.pages[0] && item.pages[0].char) || 'amani' }, ...item.pages];
  }
  narr.stop(); return _runItem(mod, topic, item);
};
window.ictl.narr = narr; window.ictl.textPlayer = textPlayer; window.ictl.runItem = window.runItem;
