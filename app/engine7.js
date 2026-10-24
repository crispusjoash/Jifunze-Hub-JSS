// engine7.js: a small, offline visual-programming environment (blocks that snap together, a stage, Run, automatic checking).
//  kinds.blocks   : a puzzle or build-your-own-app page.  p = { title, goal, palette:[types], start:{x,y,dir}, flag:{x,y}, preload:[...], maxBlocks, check:{...}, hint, solution:[...] }
//  Programs are arrays of { t:type, v:{n,s}, a:[...], b:[...] } (a = body / "then", b = "else").
//  explore pages accept img.vpl for a drawn visual-programming screen.
const BLK = {
  move: { cat: 'motion', pre: 'move', params: [{ k: 'n', type: 'number', d: 50 }], post: 'steps' },
  turnR: { cat: 'motion', pre: 'turn right', params: [{ k: 'n', type: 'number', d: 90 }], post: '°' },
  turnL: { cat: 'motion', pre: 'turn left', params: [{ k: 'n', type: 'number', d: 90 }], post: '°' },
  penDown: { cat: 'pen', pre: 'pen down' }, penUp: { cat: 'pen', pre: 'pen up' },
  say: { cat: 'looks', pre: 'say', params: [{ k: 's', type: 'text', d: 'Hello!' }], post: 'for 1 sec' },
  sayJoin: { cat: 'looks', pre: 'say', params: [{ k: 's', type: 'text', d: 'Hello, ' }], post: 'and the answer' },
  ask: { cat: 'sensing', pre: 'ask', params: [{ k: 's', type: 'text', d: 'What is your name?' }], post: 'and wait' },
  repeat: { cat: 'control', pre: 'repeat', params: [{ k: 'n', type: 'number', d: 4 }], c: 1 },
  ifAns: { cat: 'control', pre: 'if answer =', params: [{ k: 's', type: 'text', d: 'yes' }], c: 2, elseLabel: 'else' },
};
const CATS = { motion: ['Motion', '#7a45b8', '#fff'], pen: ['Pen', '#3b3b66', '#fff'], looks: ['Looks', '#E8A42B', '#24113D'], sensing: ['Sensing', '#1f77d0', '#fff'], control: ['Control', '#2e9e5b', '#fff'] };
const clone = (o) => JSON.parse(JSON.stringify(o));
const mkBlock = (t) => { const d = BLK[t], b = { t, v: {} }; (d.params || []).forEach((p) => { b.v[p.k] = p.d; }); if (d.c) b.a = []; if (d.c === 2) b.b = []; return b; };
const countBlocks = (L) => L.reduce((n, b) => n + 1 + countBlocks(b.a || []) + countBlocks(b.b || []), 0);
const hasType = (L, t) => L.some((b) => b.t === t || hasType(b.a || [], t) || hasType(b.b || [], t));

// ---------- interpreter
const SW = 460, SH = 290;
async function runProgram(prog, spec, ui) {
  const fast = window.ictlFast || (ui && ui.silent), S = { x: spec.start.x, y: spec.start.y, dir: spec.start.dir || 0, pen: false, trail: [], said: [], answer: '', steps: 0, stop: false };
  const wait = (ms) => (fast ? Promise.resolve() : new Promise((r) => setTimeout(r, ms)));
  ui && ui.draw && ui.draw(S, true);
  const exec = async (list) => {
    for (const b of list) {
      if (S.stop || (ui && ui.stopped && ui.stopped())) { S.stop = true; return; } if (++S.steps > 2000) { S.stop = true; S.error = 'This program runs for too long.'; return; }
      ui && ui.hilite && ui.hilite(b, true);
      const n = +(b.v && b.v.n) || 0;
      switch (b.t) {
        case 'move': { const nx = S.x + n * Math.cos((S.dir * Math.PI) / 180), ny = S.y + n * Math.sin((S.dir * Math.PI) / 180); if (S.pen) S.trail.push([S.x, S.y, nx, ny]); S.x = nx; S.y = ny; ui && ui.draw && ui.draw(S); await wait(Math.min(700, 120 + Math.abs(n) * 3)); break; }
        case 'turnR': S.dir += n; ui && ui.draw && ui.draw(S); await wait(280); break;
        case 'turnL': S.dir -= n; ui && ui.draw && ui.draw(S); await wait(280); break;
        case 'penDown': S.pen = true; await wait(120); break;
        case 'penUp': S.pen = false; await wait(120); break;
        case 'say': S.said.push(String(b.v.s)); ui && ui.say && ui.say(String(b.v.s)); await wait(1000); ui && ui.say && ui.say(''); break;
        case 'sayJoin': { const t = String(b.v.s) + S.answer; S.said.push(t); ui && ui.say && ui.say(t); await wait(1100); ui && ui.say && ui.say(''); break; }
        case 'ask': { const q = String(b.v.s); S.asked = (S.asked || []).concat(q); S.answer = ui && ui.ask ? await ui.ask(q) : ''; break; }
        case 'repeat': for (let i = 0; i < Math.min(50, n); i++) { await exec(b.a); if (S.stop) return; } break;
        case 'ifAns': await exec(String(S.answer).trim().toLowerCase() === String(b.v.s).trim().toLowerCase() ? b.a : b.b); break;
      }
      ui && ui.hilite && ui.hilite(b, false);
    }
  };
  await exec(prog); return S;
}
const near = (a, b, t) => Math.hypot(a.x - b.x, a.y - b.y) <= t;
function evaluate(S, prog, p) {
  const c = p.check; if (c.maxBlocks && countBlocks(prog) > c.maxBlocks) return { ok: false, msg: `Good thinking, but use at most ${c.maxBlocks} blocks. Try a loop (repeat).` };
  if (c.needs) for (const t of c.needs) if (!hasType(prog, t)) return { ok: false, msg: `Your program should use the "${BLK[t].pre}" block.` };
  if (S.error) return { ok: false, msg: S.error };
  if (c.kind === 'reach') return near(S, p.flag, 14) ? { ok: true, msg: 'The owl reached the flag!' } : { ok: false, msg: `Not yet. The owl stopped ${Math.round(Math.hypot(S.x - p.flag.x, S.y - p.flag.y))} steps from the flag. Check your numbers and turns.` };
  if (c.kind === 'square') { const t = S.trail; if (t.length !== 4) return { ok: false, msg: `A square has 4 sides, but your drawing has ${t.length}. Put the pen down and repeat move + turn 4 times.` };
    const L = t.map((s) => Math.hypot(s[2] - s[0], s[3] - s[1])), same = L.every((l) => Math.abs(l - L[0]) < 4), closed = Math.hypot(t[3][2] - t[0][0], t[3][3] - t[0][1]) < 6;
    return same && closed && L[0] >= 50 ? { ok: true, msg: 'A perfect square!' } : { ok: false, msg: 'The sides must be equal, turn 90° each time, and end where you started.' }; }
  if (c.kind === 'story') { const s = S.said; return s.length >= c.min && s.every((x) => x.trim().length > 1) && new Set(s.map((x) => x.trim().toLowerCase())).size === s.length && (!c.first || s[0].toLowerCase().includes(c.first)) ? { ok: true, msg: 'Your story works!' } : { ok: false, msg: `Make the owl say at least ${c.min} different things, and start with "${c.first || ''}".` }; }
  return { ok: false, msg: '' };
}
async function checkTrials(prog, p) {
  for (const t of p.check.trials) { const S = await runProgram(prog, p, { silent: true, ask: async () => t.answer }); const said = S.said.join(' | ').toLowerCase();
    if (!said.includes(t.expect.toLowerCase())) return { ok: false, msg: t.fail || `When the answer is "${t.answer}", the app should say something with "${t.expect}". It said: "${S.said.join(' / ') || 'nothing'}".` }; }
  return { ok: true, msg: p.check.pass || 'Your app works for every test.' };
}

// ---------- page
kinds.blocks = (p, v, api) => {
  const sc = stage(p); v.append(sc); const a = actor(sc, 'zuri', 940, 'stand', 10); a.remove();
  const pn = el('div', 'panel vpl'); pn.style.cssText = 'left:14px;top:10px;width:986px;max-height:487px;padding:8px 12px'; sc.append(pn);
  pn.innerHTML = `<div class="vhead"><h2>${esc(p.title)}</h2><div class="vgoal">${p.goal}</div></div><div class="vcols"><div class="vpal"></div><div class="vws"><div class="vhat">when ▶ clicked</div><div class="vroot"></div></div><div class="vright"><div class="vstage"></div><div class="vbtns"><button class="vrun">▶ Run</button><button class="vstop">■ Stop</button>${p.check.kind === 'trials' ? '<button class="vchk">✔ Check my app</button>' : ''}<button class="vhint">💡 Hint</button></div><div class="vmsg"></div></div></div>`;
  quickType(pn.querySelector('h2'), 2.6);
  const palEl = pn.querySelector('.vpal'), rootEl = pn.querySelector('.vroot'), stageEl = pn.querySelector('.vstage'), msg = pn.querySelector('.vmsg'), wsEl = pn.querySelector('.vws');
  let prog = clone(p.preload || []), running = false, stopFlag = false, tries = 0, solved = false;
  // ----- stage
  const ow = ART.char('owl');
  stageEl.innerHTML = `<svg viewBox="0 0 ${SW} ${SH}" width="${SW}" height="${SH}"><rect width="${SW}" height="${SH}" fill="#fffaf0"/>${Array.from({ length: 9 }, (_, i) => `<line x1="${(i + 1) * 46}" y1="0" x2="${(i + 1) * 46}" y2="${SH}" stroke="#eadfcb"/>`).join('')}${Array.from({ length: 5 }, (_, i) => `<line x1="0" y1="${(i + 1) * 48}" x2="${SW}" y2="${(i + 1) * 48}" stroke="#eadfcb"/>`).join('')}
    <g class="vtrail"></g>${p.flag ? `<g transform="translate(${p.flag.x} ${p.flag.y})"><line x1="0" y1="0" x2="0" y2="-34" stroke="#24113D" stroke-width="3"/><polygon points="0,-34 24,-26 0,-18" fill="#2e9e5b" stroke="#24113D" stroke-width="2"/><circle r="4" fill="#24113D"/></g>` : ''}
    <g class="vspr"><g class="vflip"><image href="${ow}" x="-22" y="-30" width="44" height="52"/></g><g class="varr"><circle r="3" fill="#24113D"/><line x1="0" y1="0" x2="30" y2="0" stroke="#d6453d" stroke-width="4" stroke-linecap="round"/><polygon points="38,0 28,-6 28,6" fill="#d6453d"/></g></g></svg><div class="vbub"></div><div class="vask" hidden><span></span><input type="text"><button>OK</button></div>`;
  const spr = stageEl.querySelector('.vspr'), trail = stageEl.querySelector('.vtrail'), bub = stageEl.querySelector('.vbub'), askBox = stageEl.querySelector('.vask');
  const draw = (S, reset) => { if (reset) { trail.innerHTML = ''; bub.textContent = ''; bub.classList.remove('on'); } const fastNow = window.ictlFast || reset; spr.style.transition = fastNow ? 'none' : 'transform .35s linear';
    spr.setAttribute('transform', `translate(${S.x} ${S.y})`); const fl = spr.querySelector('.vflip'), ar = spr.querySelector('.varr'); fl.setAttribute('transform', Math.cos((S.dir * Math.PI) / 180) < -0.1 ? 'scale(-1 1)' : ''); ar.style.transformOrigin = '0 0'; ar.style.transition = fastNow ? 'none' : 'transform .25s'; ar.style.transform = `translate(0px, 6px) rotate(${S.dir}deg)`;
    if (S.trail.length) { const t = S.trail[S.trail.length - 1]; if (trail.childElementCount < S.trail.length) trail.insertAdjacentHTML('beforeend', `<line x1="${t[0]}" y1="${t[1]}" x2="${t[2]}" y2="${t[3]}" stroke="#5B2C8F" stroke-width="4" stroke-linecap="round"/>`); } };
  draw({ x: p.start.x, y: p.start.y, dir: p.start.dir || 0, trail: [] }, true);
  // ----- workspace rendering and dragging
  const blockEl = (b, inPal) => {
    const d = BLK[b.t], cat = CATS[d.cat]; const e = el('div', 'vb' + (d.c ? ' vc' : '')); e.style.setProperty('--bc', cat[1]); e.style.setProperty('--bt', cat[2]); e._b = b;
    const head = el('div', 'vbh'); head.append(el('span', '', esc(d.pre))); (d.params || []).forEach((pa) => { const i = el('input', 'vin'); i.type = pa.type === 'number' ? 'number' : 'text'; i.value = b.v[pa.k]; if (inPal) i.disabled = true; i.style.width = pa.type === 'number' ? '62px' : Math.min(230, 20 + String(b.v[pa.k]).length * 8) + 'px'; i.oninput = () => { b.v[pa.k] = pa.type === 'number' ? +i.value : i.value; if (pa.type !== 'number') i.style.width = Math.min(230, 20 + i.value.length * 8) + 'px'; }; i.onpointerdown = (ev) => ev.stopPropagation(); head.append(i); });
    if (d.post) head.append(el('span', '', esc(d.post))); if (!inPal) { const x = el('button', 'vx', '×'); x.title = 'Remove'; x.onpointerdown = (ev) => ev.stopPropagation(); x.onclick = () => { removeBlock(b); }; head.append(x); } e.append(head);
    if (d.c && !inPal) { e.append(listEl(b.a, 'vslot')); if (d.c === 2) { e.append(el('div', 'vbh velse', esc(d.elseLabel))); e.append(listEl(b.b, 'vslot')); } e.append(el('div', 'vcb')); }
    if (!inPal) head.onpointerdown = (ev) => startDrag(ev, b, e); else e.onpointerdown = (ev) => startDrag(ev, null, e, b.t);
    return e;
  };
  const listEl = (list, cls) => { const w = el('div', cls || 'vlist'); w._l = list; const dz = () => { const d = el('div', 'dz'); return d; }; let d0 = dz(); d0._l = list; d0._i = 0; w.append(d0); list.forEach((b, i) => { w.append(blockEl(b)); const d = dz(); d._l = list; d._i = i + 1; w.append(d); }); return w; };
  const parentOf = (L, b) => { const i = L.indexOf(b); if (i >= 0) return L; for (const x of L) { for (const k of ['a', 'b']) if (x[k]) { const r = parentOf(x[k], b); if (r) return r; } } return null; };
  function removeBlock(b) { const L = parentOf(prog, b); if (L) { L.splice(L.indexOf(b), 1); render(); } }
  function render() { rootEl.innerHTML = ''; const w = listEl(prog, 'vlist'); rootEl.append(w); pn.querySelector('.vcount') && (pn.querySelector('.vcount').textContent = countBlocks(prog)); }
  p.palette.forEach((t) => { const grp = BLK[t].cat; if (!palEl.querySelector(`[data-c="${grp}"]`)) palEl.append(Object.assign(el('div', 'vcat', CATS[grp][0]), { }), (() => { const g = el('div', 'vcg'); g.dataset.c = grp; return g; })()); palEl.querySelector(`[data-c="${grp}"]`).append(blockEl(mkBlock(t), true)); });
  function add(t, L, i) { const b = mkBlock(t); (L || prog).splice(i == null ? (L || prog).length : i, 0, b); render(); }
  palEl.addEventListener('click', (ev) => { const e = ev.target.closest('.vb'); if (!e || ev.detail === 0 || e._drag) return; add(e._b.t); });
  let ghost = null;
  function startDrag(ev, b, e, newType) {
    if (running || ev.target.closest('input,button')) return; ev.preventDefault(); const x0 = ev.clientX, y0 = ev.clientY; let moved = false, held = b;
    const mv = (m) => { if (!moved && Math.hypot(m.clientX - x0, m.clientY - y0) < 6) return; if (!moved) { moved = true; e._drag = true; if (b) { removeBlock(b); held = b; } else held = mkBlock(newType); ghost = el('div', 'vghost'); ghost.append(blockEl(clone(held), true)); document.body.append(ghost); }
      ghost.style.left = m.clientX + 'px'; ghost.style.top = m.clientY + 'px'; const dz = nearest(m.clientX, m.clientY); pn.querySelectorAll('.dz.on').forEach((d) => d.classList.remove('on')); dz && dz.classList.add('on'); };
    const up = (m) => { removeEventListener('pointermove', mv); removeEventListener('pointerup', up); setTimeout(() => { e._drag = false; }, 0); if (!moved) { if (!b) return; return; } ghost && ghost.remove(); ghost = null; const dz = nearest(m.clientX, m.clientY); pn.querySelectorAll('.dz.on').forEach((d) => d.classList.remove('on'));
      const over = document.elementFromPoint(m.clientX, m.clientY); if (dz && over && !over.closest('.vpal')) { dz._l.splice(dz._i, 0, held); } render(); };
    addEventListener('pointermove', mv); addEventListener('pointerup', up);
  }
  function nearest(cx, cy) { let best = null, bd = 70; pn.querySelectorAll('.vroot .dz').forEach((d) => { const r = d.getBoundingClientRect(); const dd = Math.hypot(cx - (r.left + 24), cy - (r.top + r.height / 2)); if (dd < bd) { bd = dd; best = d; } }); return best; }
  // ----- running and checking
  const say = (t) => { bub.textContent = t; bub.classList.toggle('on', !!t); };
  const ui = { draw, say, hilite: (b, on) => { b._el && b._el.classList.toggle('run', on); }, stopped: () => stopFlag,
    ask: (q) => new Promise((res) => { askBox.hidden = false; askBox.querySelector('span').textContent = q; const inp = askBox.querySelector('input'); inp.value = ''; inp.focus(); const go = () => { askBox.hidden = true; res(inp.value); }; askBox.querySelector('button').onclick = go; inp.onkeydown = (e) => { if (e.key === 'Enter') go(); }; }) };
  const show = (ok, t) => { msg.className = 'vmsg ' + (ok ? 'good' : 'bad'); msg.textContent = t; };
  async function done(S) {
    if (solved) return; tries++; let r;
    if (p.check.kind === 'trials') { r = { ok: null }; } else r = evaluate(S, prog, p);
    if (r.ok === null) { show(true, 'Program finished. Click "Check my app" to test it with different answers.'); return; }
    show(r.ok, r.msg); if (r.ok) win(); else { sfx.play('bad'); if (tries >= 3) pn.querySelector('.vhint').textContent = '💡 Show me'; }
  }
  function win() { solved = true; sfx.play('cheer'); confetti(sc); api.record(tries <= 2); api.unlock(); }
  async function run() { if (running) return; running = true; stopFlag = false; msg.className = 'vmsg'; msg.textContent = ''; pn.classList.add('running'); let S; try { S = await runProgram(prog, p, ui); } catch (e) { show(false, 'Something went wrong in the program.'); } pn.classList.remove('running'); running = false; if (S && !stopFlag) await done(S); return S; }
  pn.querySelector('.vrun').onclick = run; pn.querySelector('.vstop').onclick = () => { stopFlag = true; askBox.hidden = true; draw({ x: p.start.x, y: p.start.y, dir: p.start.dir || 0, trail: [] }, true); };
  const chk = pn.querySelector('.vchk'); if (chk) chk.onclick = async () => { if (running) return; if (!hasType(prog, 'ask') && p.check.needsAsk !== false) { show(false, 'Your app should use an "ask" block so that people can type an answer.'); return; } const r = await checkTrials(prog, p); tries++; show(r.ok, r.msg); if (r.ok) win(); else { sfx.play('bad'); if (tries >= 3) pn.querySelector('.vhint').textContent = '💡 Show me'; } };
  let hintShown = false; pn.querySelector('.vhint').onclick = () => { if (tries >= 3 && p.solution && hintShown) { prog = clone(p.solution); render(); show(true, 'Here is one solution. Click Run to see it work.'); return; } hintShown = true; show(true, p.hint || 'Think about it step by step.'); };
  // keep a link from each block to its element so the running block can be highlighted
  const _render = render; render = function () { _render(); rootEl.querySelectorAll('.vb').forEach((e) => { if (e._b) e._b._el = e; }); };
  render();
  window.__blk = { load: (pr) => { prog = clone(pr); render(); }, run: () => run(), check: async () => { if (p.check.kind === 'trials') { const r = await checkTrials(prog, p); tries++; show(r.ok, r.msg); if (r.ok) win(); return r; } return null; }, get solved() { return solved; }, msg: () => msg.textContent, count: () => countBlocks(prog), add: (t) => add(t), prog: () => prog };
  return { gate: true };
};

// ---------- a drawn visual-programming screen for explore pages: img.vpl
const _explore7 = kinds.explore;
kinds.explore = (p, v, api) => {
  if (p.img && p.img.vpl) {
    const W = 520, H = 400; const blockBar = (x, y, w, c, t, tc = '#fff') => `<rect x="${x}" y="${y}" width="${w}" height="26" rx="5" fill="${c}" stroke="#24113D" stroke-width="1.5"/><text x="${x + 10}" y="${y + 17}" style="font:700 12px Segoe UI" fill="${tc}">${t}</text>`;
    const g = `<rect x="4" y="4" width="512" height="392" rx="12" fill="#fff" stroke="#24113D" stroke-width="3"/><rect x="4" y="4" width="512" height="44" rx="12" fill="#5B2C8F"/><rect x="4" y="30" width="512" height="18" fill="#5B2C8F"/>
      <polygon points="404,14 404,40 426,27" fill="#2e9e5b" stroke="#fff" stroke-width="2"/><rect x="440" y="16" width="22" height="22" rx="3" fill="#d6453d" stroke="#fff" stroke-width="2"/><text x="20" y="33" style="font:800 15px Segoe UI" fill="#FFF4DE">Visual programming</text>
      <rect x="14" y="58" width="116" height="326" rx="8" fill="#f5effb" stroke="#8a5cc0" stroke-width="2"/>
      ${[['#7a45b8', 'Motion'], ['#E8A42B', 'Looks'], ['#2e9e5b', 'Control'], ['#1f77d0', 'Sensing']].map((c, i) => `<circle cx="30" cy="${76 + i * 22}" r="7" fill="${c[0]}"/><text x="44" y="${80 + i * 22}" style="font:700 12px Segoe UI" fill="#24113D">${c[1]}</text>`).join('')}
      ${blockBar(22, 176, 100, '#7a45b8', 'move 10 steps')}${blockBar(22, 210, 100, '#7a45b8', 'turn right 90°')}${blockBar(22, 244, 100, '#E8A42B', 'say Hello!', '#24113D')}${blockBar(22, 278, 100, '#2e9e5b', 'repeat 4')}
      <rect x="140" y="58" width="190" height="326" rx="8" fill="#fffaf0" stroke="#d9cdb6" stroke-width="2"/><path d="M158,82 h92 a8,8 0 0 1 8,8 v10 h-108 v-10 a8,8 0 0 1 8,-8z" fill="#E8A42B" stroke="#24113D" stroke-width="1.5"/><text x="170" y="105" style="font:700 12px Segoe UI" fill="#24113D">when ▶ clicked</text>
      ${blockBar(158, 114, 140, '#7a45b8', 'move 50 steps')}${blockBar(158, 144, 140, '#7a45b8', 'turn left 90°')}${blockBar(158, 174, 140, '#E8A42B', 'say Hello! for 1 sec', '#24113D')}
      <rect x="342" y="58" width="164" height="150" rx="8" fill="#fff" stroke="#24113D" stroke-width="2"/><image href="${ART.char('owl')}" x="384" y="86" width="64" height="84"/><line x1="470" y1="150" x2="470" y2="118" stroke="#24113D" stroke-width="3"/><polygon points="470,118 490,125 470,132" fill="#2e9e5b" stroke="#24113D" stroke-width="1.5"/>
      <rect x="342" y="218" width="164" height="166" rx="8" fill="#f5effb" stroke="#8a5cc0" stroke-width="2"/><rect x="354" y="232" width="48" height="48" rx="6" fill="#fff" stroke="#24113D" stroke-width="2"/><image href="${ART.char('owl')}" x="360" y="236" width="36" height="40"/><text x="352" y="302" style="font:700 12px Segoe UI" fill="#24113D">Sprite: Owl</text>`;
    const f = (x, y) => ({ x: x / W, y: y / H }), at = { run: f(395, 27), palette: f(72, 120), cats: f(116, 100), blocks: f(126, 226), script: f(300, 320), hat: f(268, 96), stage: f(352, 196), sprite: f(404, 150), sprites: f(378, 300), flag: f(480, 125) };
    return _explore7({ ...p, img: { html: OB.svg(W, H, g, 'big') }, parts: p.parts.map((pt) => (pt.at ? { ...pt, x: at[pt.at].x, y: at[pt.at].y } : pt)) }, v, api);
  }
  return _explore7(p, v, api);
};
