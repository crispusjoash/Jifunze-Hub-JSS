// engine2.js: video-style cover and play posters, rich flip cards, picture / true-false / drag questions, sounds.
// Loaded after engine.js; overrides kinds.cards, kinds.scene, playQuiz and playAssessment.
const NOCOVER = /nocover/.test(location.search);
$('#brand').innerHTML = wordmark(22);

// ---------- sounds (generated, no files)
const sfx = (() => {
  let ac = null, muted = store.get('muted', false);
  const tone = (f, t0, d, type = 'sine', v = 0.12) => { const o = ac.createOscillator(), g = ac.createGain(); o.type = type; o.frequency.setValueAtTime(f, ac.currentTime + t0); g.gain.setValueAtTime(v, ac.currentTime + t0); g.gain.exponentialRampToValueAtTime(0.0001, ac.currentTime + t0 + d); o.connect(g).connect(ac.destination); o.start(ac.currentTime + t0); o.stop(ac.currentTime + t0 + d + 0.02); };
  const seq = { ok: [[660, 0, .12], [880, .1, .2]], bad: [[220, 0, .18, 'sawtooth'], [165, .15, .25, 'sawtooth']], flip: [[520, 0, .08], [780, .06, .1]], click: [[700, 0, .06]], cheer: [[523, 0, .12], [659, .1, .12], [784, .2, .12], [1047, .3, .35]], whoosh: [[200, 0, .5, 'triangle', .08], [500, .15, .5, 'triangle', .06]] };
  return { play(n) { if (muted) return; try { ac = ac || new (window.AudioContext || window.webkitAudioContext)(); (seq[n] || []).forEach((a) => tone(...[a[0], a[1], a[2], a[3], a[4]])); } catch (_) {} },
    toggle() { muted = !muted; store.set('muted', muted); $('#t-snd').textContent = muted ? '🔇' : '🔊'; }, get muted() { return muted; } };
})();
$('#t-snd').textContent = sfx.muted ? '🔇' : '🔊'; $('#t-snd').onclick = () => sfx.toggle();
document.addEventListener('click', (e) => { if (e.target.closest('#bar button')) sfx.play('click'); });

const COLORS = ['#E8A42B', '#5B2C8F', '#8a5cc0', '#2e9e5b', '#FFF4DE', '#cdb6e8'];
function confetti(root) { for (let i = 0; i < 34; i++) { const c = el('div', 'conf'); c.style.cssText = `left:${10 + Math.random() * 80}%;top:-10px;background:${COLORS[i % COLORS.length]};--dx:${(Math.random() - 0.5) * 160}px;animation-delay:${Math.random() * 0.25}s`; root.append(c); setTimeout(() => c.remove(), 1800); } }
function sparkles(root, x, y) { for (let i = 0; i < 12; i++) { const s = el('div', 'spark'); s.style.cssText = `left:${x}px;top:${y}px;background:${COLORS[i % COLORS.length]};--dx:${(Math.random() - 0.5) * 120}px;--dy:${(Math.random() - 0.7) * 100}px`; root.append(s); setTimeout(() => s.remove(), 1000); } }

// ---------- video-style cover
function cover() {
  const c = el('div', ''); c.id = 'cover';
  const cast = ['zuri', 'baraka', 'amani', 'owl'].map((w, i) => `<div class="cast" style="transition-delay:${0.2 + i * 0.15}s">${person(w, i % 2 ? 'wave' : 'stand', w === 'owl' ? 170 : 250)}</div>`).join('');
  c.innerHTML = `<div class="blob" style="left:-60px;top:380px;width:260px;height:260px"></div><div class="blob" style="right:-40px;top:20px;width:200px;height:200px;animation-delay:-3s"></div>
    <div class="lm">${wordmark(54)}</div><div class="sub"><b>Junior Secondary School (JSS)</b> &nbsp;|&nbsp; Grades 7, 8 and 9<div class="subj">Mathematics &nbsp;|&nbsp; English &nbsp;|&nbsp; Kiswahili &nbsp;|&nbsp; Arabic &nbsp;|&nbsp; Mandarin &nbsp;|&nbsp; French &nbsp;|&nbsp; Religious Education &nbsp;|&nbsp; Pre-Technical Studies &nbsp;|&nbsp; Creative Arts and Sports &nbsp;|&nbsp; Integrated Science &nbsp;|&nbsp; Agriculture and Nutrition &nbsp;|&nbsp; Social Studies &nbsp;|&nbsp; German</div></div>
    <div class="tag2">Let's learn!</div><div class="play"><i></i></div><div class="cap">Click to play</div><div class="intro-cast">${cast}</div><div class="vbar"><i></i></div>`;
  frame.append(c); let busy = false;
  c.onclick = () => { if (busy) return; busy = true; sfx.play('whoosh'); c.classList.add('go'); setTimeout(() => sfx.play('cheer'), 900);
    setTimeout(() => { c.classList.add('out'); setTimeout(() => c.remove(), 700); }, 3300); };
  return c;
}

// ---------- scene posters (video-style play button before each scene)
const sceneBase = kinds.scene;
kinds.scene = (p, v, api) => {
  const r = sceneBase(p, v, api); if (api.index !== 0 || p.poster === false) return r;
  const sc = v.querySelector('.scene'), bub = () => sc.querySelector('.bubble'); const title = $('#strip').textContent.split(' | ').pop();
  const po = el('div', 'poster', `<div class="plogo">${wordmark(20)}</div><div class="pbtn"><i></i></div><div class="pt">${esc(title)}</div><div class="ps">Click play to watch</div>`); sc.append(po);
  const b0 = bub(); if (b0) b0.style.visibility = 'hidden'; let started = false;
  const start = () => { if (started) return; started = true; sfx.play('click'); po.classList.add('out'); const b = bub(); if (b) b.style.visibility = ''; setTimeout(() => po.remove(), 450); };
  po.onclick = start; return { advance: () => { if (!started) { start(); return true; } return r.advance(); } };
};

// ---------- rich flip cards
kinds.cards = (p, v, api) => {
  const { a, pn } = activity(p, v, p.title, ''); pn.querySelector('p').remove(); const N = p.cards.length; let seen = 0;
  const bar = el('div', 'flipbar', `<span class="discovered">Discovered 0 / ${N}</span><span class="stars">${'★'.repeat(N)}</span><span style="color:#666;font-size:13px">Tap each card to flip it over.</span>`); pn.append(bar);
  const g = el('div', 'grid rich');
  p.cards.forEach((c, k) => { const ic = icon(c.icon, 72) || `<b style="font-size:34px;color:#5B2C8F">${esc(c.front[0])}</b>`;
    const f = el('div', 'flip rich', `<div class="in"><div class="face f"><div class="ic">${ic}</div><div class="nm">${c.front}</div><div class="hint">tap to flip</div></div><div class="face b"><div class="ic">${icon(c.icon, 38) || ''}</div><div class="tx"><b>${c.front}</b>${c.back}</div></div></div>`); f.style.animationDelay = k * 0.09 + 's';
    let once = false; f.onclick = () => { f.classList.toggle('on'); sfx.play('flip'); if (!once) { once = true; f.classList.add('seen'); seen++; const r = f.getBoundingClientRect(), pr = pn.getBoundingClientRect(), s = pr.width / pn.offsetWidth; sparkles(pn, (r.left - pr.left) / s + f.offsetWidth / 2, (r.top - pr.top) / s + 20);
      bar.querySelector('.discovered').textContent = `Discovered ${seen} / ${N}`; bar.querySelector('.stars').innerHTML = `<span class="on">${'★'.repeat(seen)}</span>${'★'.repeat(N - seen)}`;
      if (seen === N) { sfx.play('cheer'); confetti(v.querySelector('.scene')); cheer(a); api.unlock(); } } }; g.append(f); });
  pn.append(g); return { gate: true };
};

// ---------- question builder (mcq, image, tf, fill)
const qtype = (q) => q.type || 'mcq';
function buildQuestion(q, label, o) {
  const root = el('div', 'quiz'); const t = qtype(q); const multi = t !== 'tf' && t !== 'fill' && q.options && q.options.filter((x) => x.correct).length > 1;
  const instr = { mcq: multi ? 'Click on <b style="display:inline;border:0">all</b> the statements you think are correct. Then click on <b style="display:inline;border:0">Submit</b>.' : 'Choose the best answer, then click on <b style="display:inline;border:0">Submit</b>.',
    image: multi ? 'Click <b style="display:inline;border:0">all</b> the correct pictures, then Submit.' : 'Click the correct picture, then click on <b style="display:inline;border:0">Submit</b>.',
    tf: 'Is this statement true or false? Then click on <b style="display:inline;border:0">Submit</b>.', fill: 'Drag the words into the gaps (or click a word, then a gap). Then click on <b style="display:inline;border:0">Submit</b>.' }[t];
  root.append(el('div', 'qdots', Array.from({ length: o.n }, (_, k) => `<i class="${k < o.i ? 'on' : k === o.i ? 'cur' : ''}"></i>`).join('')));
  const qc = el('div', 'qcard', `<b>${esc(label)}</b>${t === 'fill' ? 'Complete the sentence.' : esc(q.q)}<br>${instr}`); if (q.image) qc.style.width = '640px'; root.append(qc);
  if (q.image) { const pic = el('div', 'qpic'); const sc = el('div', 'scene'); const u = ART.scene(q.image.bg || 'workshop'); sc.innerHTML = u ? `<img class="scene-img" src="${u}" style="object-position:center ${(q.image.posY ?? 0.5) * 100}%" draggable="false">` : sceneSVG(q.image.bg || 'workshop', (q.image.props || []).map((x) => PROPS[x.k](...x.a)).join('')); pic.append(sc); root.append(pic); }
  if (q.source?.exam === 'KCPE') {
    root.classList.add('kcpe-question');
    qc.replaceChildren(el('b', '', esc(label)), document.createTextNode(q.q));
    if (/^[a-f0-9]{20}\.svg$/.test(q.kcpeDiagram || '')) {
      const url = '../art/web/sourced/kcpe/' + q.kcpeDiagram;
      const figure = el('button', 'kcpe-diagram');
      figure.type = 'button';
      figure.setAttribute('aria-label', 'Enlarge diagram');
      const image = document.createElement('img');
      image.src = url;
      image.alt = q.imageAlt;
      const label = el('span', '', 'Enlarge diagram');
      figure.append(image, label);
      figure.onclick = () => {
        overlay('<div class="kcpe-zoom"><button type="button" class="kcpe-zoom-close">Close diagram</button><img src="' + esc(url) + '" alt="' + esc(q.imageAlt) + '"></div>');
        const close = $('#overlay .kcpe-zoom-close');
        if (close) {
          close.focus();
          close.onclick = () => { $('#overlay').hidden = true; figure.focus(); };
          close.parentElement.onkeydown = event => { if (event.key === 'Escape') close.click(); };
        }
      };
      root.classList.add('kcpe-with-diagram');
      root.append(figure);
    }
  }
  const change = () => o.onChange && o.onChange(); let items = [];
  if (t === 'mcq') { const wrap = el('div', 'opts'); items = q.options.map((op, k) => { const d = el('div', 'opt', `<span class="n">${k + 1}</span><span>${op.text}</span>`); d.onclick = () => { if (d.locked) return; sfx.play('click'); if (multi) d.classList.toggle('sel'); else { items.forEach((x) => x.classList.remove('sel')); d.classList.add('sel'); } change(); }; wrap.append(d); return d; }); root.append(wrap); }
  if (t === 'image' || t === 'tf') { const wrap = el('div', 'tiles' + (t === 'tf' ? ' tf' : q.options.length === 3 ? ' three' : '')); if (q.image) wrap.style.top = '210px';
    const opts = t === 'tf' ? [{ label: 'True', big: '✔', c: '#2e9e5b' }, { label: 'False', big: '✘', c: '#d6453d' }] : q.options;
    items = opts.map((op, k) => { const pic = op.block ? OB.thumb(op.block) : op.icon ? icon(op.icon, 110) : op.angle != null ? ladderAngle(op.angle, 120) : op.big ? `<div class="big" style="color:${op.c}">${op.big}</div>` : '';
      const d = el('div', 'tile', `${pic}<div class="lab">${esc(op.label || '')}</div>`); d.onclick = () => { if (d.locked) return; sfx.play('click'); if (multi) d.classList.toggle('sel'); else { items.forEach((x) => x.classList.remove('sel')); d.classList.add('sel'); } change(); }; wrap.append(d); return d; }); root.append(wrap); }
  let slots = [], chips = [];
  if (t === 'fill') {
    const box = el('div', 'fillq'); const sent = el('div', 'sent', q.text.replace(/\{(\d+)\}/g, '<span class="slot" data-k="$1"></span>')); const bank = el('div', 'bank'); box.append(sent, bank); root.append(box); slots = [...sent.querySelectorAll('.slot')]; let picked = null;
    const free = (s) => { if (s.chip) { s.chip.classList.remove('used'); s.chip = null; } s.textContent = ''; s.classList.remove('filled'); };
    const place = (s, c) => { if (c.classList.contains('used') || s.locked) return; free(s); s.textContent = c.dataset.w; s.classList.add('filled'); s.chip = c; c.classList.add('used'); c.classList.remove('pick'); picked = null; sfx.play('click'); change(); };
    slots.forEach((s) => { s.onclick = () => { if (s.locked) return; if (picked) place(s, picked); else if (s.chip) { free(s); change(); } }; });
    chips = q.bank.map((w) => { const c = el('div', 'wchip', esc(w)); c.dataset.w = w; bank.append(c);
      c.onpointerdown = (e) => { if (c.classList.contains('used')) return; e.preventDefault(); const g = c.cloneNode(true); g.className = 'wchip ghost'; document.body.append(g); const x0 = e.clientX, y0 = e.clientY; let moved = false;
        const mv = (ev) => { g.style.left = ev.clientX + 'px'; g.style.top = ev.clientY + 'px'; if (Math.hypot(ev.clientX - x0, ev.clientY - y0) > 6) moved = true; slots.forEach((s) => s.classList.remove('over')); const tg = document.elementFromPoint(ev.clientX, ev.clientY); const sl = tg && tg.closest && tg.closest('.slot'); if (sl) sl.classList.add('over'); };
        const up = (ev) => { removeEventListener('pointermove', mv); removeEventListener('pointerup', up); g.remove(); slots.forEach((s) => s.classList.remove('over')); const tg = document.elementFromPoint(ev.clientX, ev.clientY); const sl = tg && tg.closest && tg.closest('.slot');
          if (moved && sl) place(sl, c); else if (!moved) { chips.forEach((x) => x.classList.remove('pick')); if (picked === c) picked = null; else { picked = c; c.classList.add('pick'); } } };
        mv(e); addEventListener('pointermove', mv); addEventListener('pointerup', up); }; return c; });
  }
  const ready = () => (t === 'fill' ? slots.every((s) => s.chip) : items.some((x) => x.classList.contains('sel')));
  const check = () => (t === 'fill' ? slots.every((s, k) => (s.textContent || '').toLowerCase() === String(q.answers[k]).toLowerCase())
    : t === 'tf' ? items.findIndex((x) => x.classList.contains('sel')) === (q.answer ? 0 : 1) && items.some((x) => x.classList.contains('sel'))
    : q.options.every((op, k) => !!op.correct === items[k].classList.contains('sel')) && items.some((x) => x.classList.contains('sel')));
  const lock = (reveal) => { if (t === 'fill') slots.forEach((s, k) => { s.locked = true; if (reveal) s.classList.add((s.textContent || '').toLowerCase() === String(q.answers[k]).toLowerCase() ? 'right' : 'wrong'); });
    else items.forEach((d, k) => { d.locked = true; if (!reveal) return; const good = t === 'tf' ? (q.answer ? k === 0 : k === 1) : q.options[k].correct; if (good) d.classList.add('right'); else if (d.classList.contains('sel')) d.classList.add('wrong'); }); };
  return { root, ready, check, lock, multi, t };
}

// ---------- quiz (feedback after each question) and assessment (results at the end), sharing one runner
function runQuestions(mod, item, strip, done, assess) {
  const qs = item.questions; let i = -1, submitted = false; const res = [];
  const levels = item.levels || [[80, 'Exceeding Expectation'], [60, 'Meeting Expectation'], [40, 'Approaching Expectation'], [0, 'Below Expectation']];
  const introScreen = () => { reset(strip); const q = el('div', 'quiz'); q.innerHTML = `<div class="qcard"><b>${assess ? 'Module assessment' : 'Before you start...'}</b>${esc(item.intro || 'Try the questions that follow. Good luck!')}<br><br>There are ${qs.length} questions.</div><div class="owlbox">${owl(170)}</div>`; view.append(q);
    setUI({ strip, next: true, banner: 'Click on Next to continue.' }); ui.onNext = () => { sfx.play('click'); i = 0; question(); }; };
  function question() {
    reset(strip); submitted = false; const q = qs[i]; const b = buildQuestion(q, `Question ${i + 1}${assess ? ' of ' + qs.length : ''}`, { i, n: qs.length, onChange: () => { sb.disabled = !b.ready(); } });
    const owlb = el('div', 'owlbox', owl(170)); const sbw = el('div', 'submit'), sb = el('button', '', 'SUBMIT'); sb.disabled = true; sbw.append(sb);
    sb.onclick = () => { submitted = true; sb.disabled = true; const ok = b.check(); res.push({ ok, topic: q.topic, outcome: q.outcome }); b.lock(!assess);
      if (!assess) { const ow = owlb.querySelector('.owl'); ow.classList.add(ok ? 'hop' : 'oops'); sfx.play(ok ? 'ok' : 'bad'); if (ok) confetti(b.root); owlb.querySelector('.bubble')?.remove();
        owlb.append(el('div', 'bubble', ok ? esc(q.right || 'Well done!') : esc(q.wrong || "That's not right. We'll tell you which topics you may need to look at again when you've finished the questions."))); setUI({ strip, next: true, banner: 'Click on Next to move on.', fill: (i + 1) / qs.length }); }
      else { sfx.play('click'); if (++i < qs.length) question(); else results(); } };
    b.root.append(sbw, owlb); view.append(b.root); setUI({ strip, next: false, fill: i / qs.length });
    ui.onNext = () => { if (!submitted) return; if (++i < qs.length) question(); else results(); };
  }
  function results() {
    reset(strip); const score = res.filter((r) => r.ok).length, pct = Math.round((100 * score) / qs.length); let html;
    if (!assess) { const weak = [...new Set(res.filter((r) => !r.ok).map((r) => r.topic).filter(Boolean))];
      html = `<h2>Quick questions: results</h2><div class="big">${score} / ${qs.length}</div><p>${pct >= 70 ? 'Great work!' : pct >= 40 ? 'Good try. A little more practice will help.' : 'Keep going. Review the lesson and try again.'}</p>${weak.length ? `<h3>Topics to look at again</h3><ul>${weak.map((t) => `<li>${esc(t)}</li>`).join('')}</ul>` : '<p><b>You answered every question correctly.</b></p>'}`; }
    else { const level = levels.find((l) => pct >= l[0])[1];
      const rows = (mod.outcomes || []).map((oc) => { const rr = res.filter((r) => r.outcome === oc.id); if (!rr.length) return ''; const p = Math.round((100 * rr.filter((r) => r.ok).length) / rr.length); return `<tr><td>${esc(oc.text)}</td><td><div class="meter"><i style="width:${p}%"></i></div></td><td>${p}%</td><td>${p >= 60 ? '✓' : 'Revisit: ' + esc(oc.topic || '')}</td></tr>`; }).join('');
      html = `<h2>Module assessment: results</h2><div class="big">${pct}%</div><p><b>${esc(level)}</b> (indicative level)</p><table class="lv"><tr><th>Outcome</th><th></th><th></th><th>Next step</th></tr>${rows}</table>`; item._level = level; }
    const r = el('div', 'result', html); view.append(r); if (pct >= 70) { sfx.play('cheer'); confetti(r); }
    setUI({ strip, next: true, banner: 'Click on Next to return to the module map.', fill: 1 }); ui.onNext = () => done({ score: pct, level: item._level });
  }
  introScreen();
}
window.playQuiz = (mod, item, strip, done) => runQuestions(mod, item, strip, done, false);
window.playAssessment = (mod, item, strip, done) => runQuestions(mod, item, strip, done, true);

if (!NOCOVER) cover();
window.ictl.cover = cover; window.ictl.sfx = sfx;
