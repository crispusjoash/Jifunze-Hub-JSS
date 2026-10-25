// engine14.js: directed scenes ("movie" slides). p.beats = [ [element, ...], ... ]. Each beat plays in turn; its elements enter at their own position, in their own style and manner.
//  text:  { k:'text', t:'html', x, y, w, s:fontPx, st:'plain|band|bubble|sticker|tag|big|card', c:'purple|amber|blue|teal|coral|green|ink|white|sun', a:'pop|left|right|up|down|zoom|spin|drop|wipe|fade|type', d:delaySeconds, r:rotationDeg, out:true }
//  image: { k:'img', img:'hammer', x, y (centre), w, h?, a, d, r, label:'caption', out:true }       shape: { k:'shape', sh:'ring|dot|bar', x, y (centre), w, h?, c, a, d }
// `out:true` makes an element leave when the next beat starts. Coordinates are stage pixels (about 1014 x 507).
(function () {
  const outer = kinds.notes, PAL = { purple: ['#6B3FA0', '#fff'], amber: ['#E8A42B', '#24113D'], blue: ['#2f5fc0', '#fff'], teal: ['#0f8b8d', '#fff'], coral: ['#F26B3A', '#fff'], green: ['#2e9e5b', '#fff'], ink: ['#24113D', '#fff'], white: ['#ffffff', '#24113D'], sun: ['#FFE88A', '#24113D'] };
  kinds.notes = (p, v, api) => {
    if (!p.beats || !p.beats.length) return outer(p, v, api);
    const sc = /^bright-/.test(p.bg || '') ? stage(p) : el('div', 'scene fsn'); sc.classList.add('directed'); v.append(sc); const fast = () => !!window.ictlFast, B = p.beats.length;
    const layer = el('div', 'dlayer'); sc.append(layer); const made = [];
    p.beats.forEach((beat, bi) => beat.forEach((e) => {
      const n = el('div', `de de-${e.k} a-${e.a || 'pop'}` + (e.k === 'text' ? ` t-${e.st || 'plain'}` : e.k === 'shape' ? ` sh-${e.sh || 'dot'}` : '')); const [bg, fg] = PAL[e.c || 'purple'] || PAL.purple;
      n.style.setProperty('--bg', bg); n.style.setProperty('--fg', fg); n.style.setProperty('--r', (e.r || 0) + 'deg'); n.style.setProperty('--d', (e.d || 0) + 's');
      if (e.k === 'text') { n.innerHTML = `<span>${e.t}</span>`; n.style.left = e.x + 'px'; n.style.top = e.y + 'px'; if (e.w) n.style.width = e.w + 'px'; n.style.fontSize = Math.round((e.s || 26) * 0.86) + 'px'; }
      else if (e.k === 'img') { const fr = e.frame === 'circle'; if (fr) n.classList.add('fr-circle'); n.innerHTML = fr ? `<div class="dc" style="width:${e.w}px"><div class="ring"><img src="${ART.cut(e.img)}" alt="" draggable="false"></div>${e.label ? `<em>${esc(e.label)}</em>` : ''}</div>` : `<div class="dc" style="width:${Math.round(e.w * 0.68)}px"><img src="${ART.cut(e.img)}" alt="" draggable="false">${e.label ? `<em>${esc(e.label)}</em>` : ''}</div>`; n.style.left = e.x + 'px'; n.style.top = e.y + 'px'; }
      else { n.innerHTML = `<div class="dc" style="width:${e.w}px;height:${e.h || e.w}px"></div>`; n.style.left = e.x + 'px'; n.style.top = e.y + 'px'; }
      layer.append(n); made.push({ n, bi, e });
    }));
    // Auto-composition: nudges elements apart (later beats move, earlier ones stay), keeps them inside the stage and above the control bar.
    const compose = () => {
      const bx = made.map((m) => { const n = m.n, c = n.querySelector('.dc'), w = c ? c.offsetWidth : n.offsetWidth, h = c ? c.offsetHeight : n.offsetHeight, x0 = parseFloat(n.style.left), y0 = parseFloat(n.style.top); return { m, c: !!c, w, h, x: c ? x0 - w / 2 : x0, y: c ? y0 - h / 2 : y0, ox: c ? x0 - w / 2 : x0, oy: c ? y0 - h / 2 : y0 }; }).filter((b) => b.w > 4 && b.h > 4);
      if (bx.length < 2) return; const L = 12, T = 12, Rr = 1002, Bt = 436, co = (a, b) => a.m.bi === b.m.bi || !((a.m.bi < b.m.bi && a.m.e.out) || (b.m.bi < a.m.bi && b.m.e.out));
      for (let it = 0; it < 80; it++) { let moved = false;
        for (let i = 0; i < bx.length; i++) for (let j = i + 1; j < bx.length; j++) { const a = bx[i], b = bx[j]; if (!co(a, b)) continue; const ox = Math.min(a.x + a.w, b.x + b.w) - Math.max(a.x, b.x) + 6, oy = Math.min(a.y + a.h, b.y + b.h) - Math.max(a.y, b.y) + 6; if (ox <= 0 || oy <= 0) continue;
          const mover = b.m.bi >= a.m.bi ? b : a, fixed = mover === b ? a : b, sx = (mover.x + mover.w / 2 < fixed.x + fixed.w / 2 ? -1 : 1), sy = (mover.y + mover.h / 2 < fixed.y + fixed.h / 2 ? -1 : 1);
          if (ox < oy) mover.x += sx * ox; else mover.y += sy * oy; moved = true; }
        bx.forEach((b) => { b.x = Math.max(L, Math.min(Rr - b.w, b.x)); b.y = Math.max(T, Math.min(Bt - b.h, b.y)); const dx = b.x - b.ox, dy = b.y - b.oy, d = Math.hypot(dx, dy); if (d > 330) { b.x = b.ox + dx * 330 / d; b.y = b.oy + dy * 330 / d; } });
        if (!moved) break; }
      bx.forEach((b) => { b.m.n.style.left = (b.c ? b.x + b.w / 2 : b.x) + 'px'; b.m.n.style.top = (b.c ? b.y + b.h / 2 : b.y) + 'px'; });
    };
    const imgs = [...layer.querySelectorAll('img')]; Promise.all(imgs.map((im) => (im.complete ? 0 : new Promise((r) => { im.onload = im.onerror = r; })))).then(() => requestAnimationFrame(compose));
    const bar = el('div', 'vbar2 sl-bar', '<button class="vb-play" title="Pause / play">⏸</button><button class="vb-re" title="Replay">↻</button><div class="vb-track"><i></i></div><span class="vb-note">Playing</span>'); sc.append(bar);
    const fill = bar.querySelector('.vb-track i'), pb = bar.querySelector('.vb-play'), note = bar.querySelector('.vb-note'); let k = -1, timer = null, paused = false, finished = false;
    const show = (level) => { made.forEach(({ n, bi, e }) => { const gone = !!(e.out && bi < level), on = bi <= level && !gone; n.classList.toggle('in', on); n.classList.toggle('gone', gone); if (on && bi === level && e.a === 'type' && !n.dataset.typed) quickType(n.querySelector('span'), 2.2); }); fill.style.width = Math.round(((level + 1) / B) * 100) + '%'; };
    const dur = (bi) => fast() ? 150 : Math.max(1700, 900 + p.beats[bi].reduce((a, e) => a + (e.k === 'text' ? e.t.replace(/<[^>]+>/g, '').length * 34 : 150), 0));
    let sum = null; const finishAll = () => { finished = true; clearTimeout(timer); show(B - 1); pb.textContent = '▶'; pb.disabled = true; note.textContent = 'Done';
      if (p.bullets && !sum) { setTimeout(() => { if (!finished || sum) return; layer.classList.add('dim'); sum = el('div', 'card psummary dsum', `<div class="head"><i></i><i></i><i></i></div><div class="body"><h3>${p.title}</h3><ul>${p.bullets.map((b) => `<li>${b}</li>`).join('')}</ul></div>`); fitCls(sum, p.bullets.join(' ').length + p.title.length); sc.append(sum); sum.querySelectorAll('li').forEach((li, i) => { li.style.opacity = 0; li.style.animation = `fadeup .4s ${0.15 + i * 0.12}s forwards`; }); }, fast() ? 50 : 1800); } };
    const step = () => { if (paused || finished) return; k++; if (k >= B) return finishAll(); show(k); sfx.play('click'); timer = setTimeout(step, dur(k)); };
    const start = () => { clearTimeout(timer); k = -1; paused = false; finished = false; pb.disabled = false; pb.textContent = '⏸'; note.textContent = 'Playing'; made.forEach(({ n }) => { n.classList.remove('in', 'gone'); n.dataset.typed = ''; }); if (sum) { sum.remove(); sum = null; layer.classList.remove('dim'); } show(-1); timer = setTimeout(step, 500); };
    pb.onclick = () => { if (finished) return; paused = !paused; pb.textContent = paused ? '▶' : '⏸'; note.textContent = paused ? 'Paused' : 'Playing'; if (!paused) { k = Math.max(-1, k - 1); step(); } else clearTimeout(timer); };
    bar.querySelector('.vb-re').onclick = start; start();
    return { advance: () => { if (!finished) { finishAll(); return true; } return false; } };
  };
})();
