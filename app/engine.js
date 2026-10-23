// Lesson engine: lessons are JSON (content/**), pages are interactive components. No network; progress in localStorage.
const $ = (s) => document.querySelector(s);
const el = (tag, cls, html) => { const e = document.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; return e; };
const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const store = { get(k, d) { try { return JSON.parse(localStorage.getItem(k)) ?? d; } catch (_) { return d; } }, set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (_) {} } };

const MASCOT = `<svg viewBox="0 0 120 130" width="130"><ellipse cx="60" cy="78" rx="42" ry="46" fill="#E8A42B"/><ellipse cx="60" cy="88" rx="26" ry="30" fill="#FFF4DE"/>
<circle cx="42" cy="58" r="15" fill="#fff" stroke="#24113D" stroke-width="3"/><circle cx="78" cy="58" r="15" fill="#fff" stroke="#24113D" stroke-width="3"/>
<circle cx="44" cy="60" r="6" fill="#24113D"/><circle cx="76" cy="60" r="6" fill="#24113D"/><path d="M54 70 L66 70 L60 82Z" fill="#24113D"/>
<path d="M22 40 L36 30 L38 46Z M98 40 L84 30 L82 46Z" fill="#24113D"/></svg>`;

const state = { course: null, lesson: null, page: 0, done: {} , solved: false };
const kinds = {};

// ---- page components. Each returns {gate:boolean} meaning Next stays locked until solved.
kinds.intro = (p, s) => { const r = el('div', 'row'); r.append(el('div', 'mascot', MASCOT), el('div', 'bubble', `<h2>${esc(p.title || '')}</h2>${esc(p.text)}`)); s.append(r); };

kinds.explain = (p, s) => { s.append(el('h2', '', esc(p.title))); const ul = el('ul', 'bullets'); p.bullets.forEach((b, i) => { const li = el('li', '', b); li.style.animationDelay = i * 0.35 + 's'; ul.append(li); }); s.append(ul); };

kinds.cards = (p, s) => { s.append(el('h2', '', esc(p.title)), el('p', '', 'Tap each card to flip it.')); const g = el('div', 'grid'); let seen = 0; p.cards.forEach((c) => { const f = el('div', 'flip', `<div class="in"><div class="face f">${c.front}</div><div class="face b">${c.back}</div></div>`); let once = false; f.onclick = () => { f.classList.toggle('on'); if (!once) { once = true; if (++seen === p.cards.length) unlock(); } }; g.append(f); }); s.append(g); return { gate: true }; };

kinds.mcq = (p, s) => {
  s.append(el('div', 'card', `<b>${esc(p.question)}</b>${p.multi ? '<br>Click <b>all</b> the correct answers, then Submit.' : ''}`));
  const opts = p.options.map((o, i) => { const d = el('div', 'opt', `<span class="n">${i + 1}</span><span>${o.text}</span>`); d.onclick = () => { if (done) return; if (p.multi) d.classList.toggle('sel'); else { opts.forEach((x) => x.classList.remove('sel')); d.classList.add('sel'); } }; return d; });
  s.append(...opts); let done = false; const fb = el('div', 'fb'); const b = el('button', 'btn', 'Submit');
  b.onclick = () => { const ok = p.options.every((o, i) => !!o.correct === opts[i].classList.contains('sel')) && opts.some((x) => x.classList.contains('sel')); done = true; b.disabled = true;
    opts.forEach((x, i) => { if (p.options[i].correct) x.classList.add('right'); else if (x.classList.contains('sel')) x.classList.add('wrong'); });
    fb.className = 'fb ' + (ok ? 'good' : 'bad'); fb.textContent = ok ? (p.right || 'Well done!') : (p.wrong || 'Not quite. The green answers are correct.'); record(ok); unlock(); };
  s.append(b, fb); return { gate: true };
};

kinds.match = (p, s) => {
  s.append(el('h2', '', esc(p.prompt)), el('p', '', 'Click an item on the left, then its partner on the right.'));
  const L = el('div'), R = el('div'); const right = [...p.pairs.keys()].sort(() => Math.random() - 0.5); let pick = null, left = p.pairs.length, miss = 0;
  p.pairs.forEach((pr, i) => { const c = el('div', 'chip', pr[0]); c.onclick = () => { if (c.classList.contains('done')) return; L.querySelectorAll('.chip').forEach((x) => x.classList.remove('sel')); c.classList.add('sel'); pick = { i, c }; }; L.append(c); });
  right.forEach((i) => { const c = el('div', 'chip', p.pairs[i][1]); c.onclick = () => { if (!pick || c.classList.contains('done')) return;
    if (pick.i === i) { c.classList.add('done'); pick.c.classList.remove('sel'); pick.c.classList.add('done'); pick = null; if (--left === 0) { record(miss === 0); unlock(); } }
    else { miss++; c.classList.add('shake'); setTimeout(() => c.classList.remove('shake'), 350); } }; R.append(c); });
  const cols = el('div', 'cols'); cols.append(L, R); s.append(cols); return { gate: true };
};

kinds.order = (p, s) => {
  s.append(el('h2', '', esc(p.prompt)), el('p', '', 'Click the steps in the correct order.'));
  const list = el('div'), got = el('div', 'card', '<b>Your order:</b><ol class="bullets" style="padding-left:20px"></ol>'); const ol = got.querySelector('ol'); let next = 0, miss = 0;
  [...p.items.keys()].sort(() => Math.random() - 0.5).forEach((i) => { const c = el('div', 'chip', p.items[i]); c.onclick = () => { if (c.classList.contains('done')) return;
    if (i === next) { c.classList.add('done'); ol.append(el('li', '', p.items[i])); if (++next === p.items.length) { record(miss === 0); unlock(); } } else { miss++; c.classList.add('shake'); setTimeout(() => c.classList.remove('shake'), 350); } }; list.append(c); });
  s.append(list, got); return { gate: true };
};

kinds.hangman = (p, s) => {
  let r = 0, score = 0;
  const round = () => { s.innerHTML = ''; const q = p.rounds[r]; let lives = 6; const ans = q.answer.toUpperCase(); const got = new Set();
    s.append(el('h2', '', `Q${r + 1}. ${esc(q.clue)}`)); const w = el('div', 'hm-word'), lv = el('div', 'lives'), kb = el('div', 'keys'), fb = el('div', 'fb');
    const draw = () => { w.textContent = [...ans].map((c) => (c === ' ' ? '  ' : got.has(c) ? c : '_')).join(' '); lv.textContent = '❤'.repeat(lives) + '♡'.repeat(6 - lives); };
    'ABCDEFGHIJKLMNOPQRSTUVWXYZ'.split('').forEach((ch) => { const k = el('button', 'key', ch); k.onclick = () => { if (k.classList.contains('used') || lives === 0) return; k.classList.add('used'); if (ans.includes(ch)) got.add(ch); else lives--; draw();
      const won = [...ans].every((c) => c === ' ' || got.has(c)); if (won || lives === 0) { if (won) score++; fb.className = 'fb ' + (won ? 'good' : 'bad'); fb.textContent = won ? 'Wow! You got it right.' : `The answer was ${ans}.`;
        const n = el('button', 'btn', r + 1 < p.rounds.length ? 'Next question' : 'Finish'); n.onclick = () => { if (++r < p.rounds.length) round(); else { s.innerHTML = ''; s.append(el('h2', '', `Game over: ${score}/${p.rounds.length}`)); record(score === p.rounds.length); unlock(); } }; fb.append(' ', n); } }; kb.append(k); });
    s.append(lv, w, kb, fb); draw(); };
  round(); return { gate: true };
};

kinds.summary = (p, s) => { const r = el('div', 'row'); r.append(el('div', 'mascot', MASCOT), el('div', 'bubble', `<h2>${esc(p.title || 'Remember')}</h2><ul>${p.points.map((x) => `<li>${x}</li>`).join('')}</ul>`)); s.append(r); };

// ---- shell
let gated = false, correct = 0, tried = 0;
function unlock() { gated = false; $('#next').disabled = false; $('#hint').textContent = 'Click on Next to continue.'; }
function record(ok) { tried++; if (ok) correct++; }

function renderPage() {
  const L = state.lesson, p = L.pages[state.page], s = $('#stage'); s.innerHTML = ''; if (L.draft) s.append(el('span', 'draft', 'DRAFT - not yet teacher reviewed'));
  const res = kinds[p.type](p, s) || {}; gated = !!res.gate && !state.done[L.id + ':' + state.page]; if (gated && p.skip) gated = false;
  $('#next').disabled = gated; $('#back').disabled = state.page === 0; $('#hint').textContent = gated ? 'Complete the activity to continue.' : 'Click on Next to continue.';
  $('#crumb').textContent = `${L.title}  |  ${p.title || p.type}`;
  $('#dots').innerHTML = L.pages.map((_, i) => `<span class="dot ${i < state.page ? 'on' : ''} ${i === state.page ? 'cur' : ''}"></span>`).join('');
  $('#next').textContent = state.page === L.pages.length - 1 ? '✓' : '→';
}
function go(d) {
  const L = state.lesson; if (d > 0 && !gated) state.done[L.id + ':' + state.page] = true;
  const n = state.page + d; if (n < 0) return; if (n >= L.pages.length) { const prog = store.get('progress', {}); prog[L.id] = { done: true, score: tried ? Math.round(100 * correct / tried) : null }; store.set('progress', prog); return menu(); }
  state.page = n; renderPage();
}
async function menu() {
  state.lesson = null; const s = $('#stage'); s.innerHTML = ''; $('#crumb').textContent = 'Choose a lesson'; $('#dots').innerHTML = ''; $('#hint').textContent = ''; $('#next').disabled = $('#back').disabled = true;
  const idx = await (await fetch('../content/index.json')).json(); const prog = store.get('progress', {});
  s.append(el('h1', '', 'Grade ' + idx.grade + ' – ' + idx.learningArea), el('p', '', 'Pick a lesson. Complete the activities to move on.'));
  const g = el('div', 'menu'); idx.lessons.forEach((l) => { const c = el('div', 'card', `<h2>${esc(l.title)}</h2><div>${esc(l.strand)}</div>${prog[l.id] ? `<div class="tick">✓ Done${prog[l.id].score != null ? ' – ' + prog[l.id].score + '%' : ''}</div>` : ''}`); c.onclick = () => open(l.file); g.append(c); }); s.append(g);
}
async function open(file) { state.lesson = await (await fetch('../content/' + file)).json(); state.page = 0; state.done = {}; correct = tried = 0; renderPage(); }
$('#next').onclick = () => go(1); $('#back').onclick = () => go(-1); $('#home').onclick = menu;
menu();
window.ictlState = state;
