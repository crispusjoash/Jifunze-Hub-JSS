// engine20.js: Fusion "Welcome"-style notes slide. A big blue heading, a bold sub-heading, short bullets with small arrow markers that are written line by line,
// and a large cut-out picture cluster on the right that melts into the page (no frames, no badges, no highlighter). Text colour, never background, marks key words.
//   page: { type:'notes', title, bullets:[...html], slide:{ sub:'... to the topic', lead:'This lesson will show you:', pics:[{img, label}] } }
(function () {
  const outer = kinds.notes;
  // grid layout of the picture area: one main cell on top, the other pictures in rows below. Cells never overlap and always sit inside the stage.
  const R = { x: 578, y: 66, w: 410, h: 372 };
  const cells = (n) => { if (n <= 1) return [{ ...R }]; const rest = n - 1, cols = Math.min(3, rest), rows = Math.ceil(rest / cols), mainH = Math.round(R.h * (rows > 1 ? 0.5 : 0.6)), gap = 8, out = [{ x: R.x, y: R.y, w: R.w, h: mainH }], cw = Math.floor((R.w - gap * (cols - 1)) / cols), ch = Math.floor((R.h - mainH - gap * rows) / rows);
    for (let i = 0; i < rest; i++) { const r = Math.floor(i / cols), c = i % cols, inRow = r === rows - 1 ? rest - r * cols : cols, off = Math.floor((R.w - (inRow * cw + (inRow - 1) * gap)) / 2); out.push({ x: R.x + off + c * (cw + gap), y: R.y + mainH + gap + r * (ch + gap), w: cw, h: ch }); } return out; };
  kinds.notes = (p, v, api) => {
    if (!p.slide) return outer(p, v, api);
    const sc = el('div', 'scene board welcome'); v.append(sc); const fast = () => !!window.ictlFast, S = p.slide, pics = S.pics || [], B = p.bullets.length;
    sc.append(el('div', 'wl-glow'));
    const col = el('div', 'wl-col', `<h1 class="wl-h1">${p.title}</h1>${S.sub ? `<div class="wl-sub">${S.sub}</div>` : ''}${S.lead ? `<div class="wl-lead">${S.lead}</div>` : ''}<ul class="wl-list">${p.bullets.map((b) => `<li><span>${b}</span></li>`).join('')}</ul>`); sc.append(col);
    const list = pics.slice(0, 7), cl = cells(list.length), imgs = list.map((it, i) => { const c = cl[i], n = el('figure', 'wl-pic', `<img src="${ART.cut(it.img)}" alt="" draggable="false">${it.label && i > 0 ? `<figcaption>${esc(it.label)}</figcaption>` : ''}`); n.style.cssText = `left:${c.x}px;top:${c.y}px;width:${c.w}px;height:${c.h}px`; sc.append(n); return n; });
    const bar = el('div', 'fsn-bar', '<span></span>'), ctrl = el('div', 'vbar2 wl-ctrl', '<button class="vb-play">⏸</button><button class="vb-re">↻</button><div class="vb-track"><i></i></div><span class="vb-note">Playing</span>'); sc.append(ctrl, bar);
    const h1 = col.querySelector('h1'), sub = col.querySelector('.wl-sub'), lead = col.querySelector('.wl-lead'), lis = [...col.querySelectorAll('li')], fill = ctrl.querySelector('.vb-track i'), pb = ctrl.querySelector('.vb-play'), note = ctrl.querySelector('.vb-note');
    const fitText = () => { let fs = 17; const limit = 428; lis.forEach((li) => (li.style.opacity = 0)); const show = () => { lis.forEach((li) => { li.dataset.o = li.style.opacity; li.style.opacity = 1; }); }; show(); while (fs > 12 && col.getBoundingClientRect().bottom - sc.getBoundingClientRect().top > limit) { fs -= 0.5; lis.forEach((li) => { li.style.fontSize = fs + 'px'; li.style.marginBottom = Math.max(6, fs - 5) + 'px'; }); } lis.forEach((li) => { li.style.opacity = ''; }); };
    requestAnimationFrame(fitText); setTimeout(fitText, 400);
    let k = -1, timer = null, paused = false, finished = false;
    const showPic = (i) => imgs[i] && imgs[i].classList.add('in');
    const finish = () => { finished = true; clearTimeout(timer); h1.classList.add('on'); sub && sub.classList.add('on'); lead && lead.classList.add('on'); lis.forEach((li) => { li.classList.add('on'); li.querySelector('span').dataset.typed = '1'; }); imgs.forEach((n) => n.classList.add('in')); fill.style.width = '100%'; pb.disabled = true; pb.textContent = '▶'; note.textContent = 'Done'; bar.innerHTML = '<span>Click on next to proceed</span>'; bar.classList.add('ready'); api.record(true); api.unlock && api.unlock(); };
    const step = () => { if (paused || finished) return; k++; if (k >= B) return finish(); const li = lis[k]; li.classList.add('on'); sfx.play('click'); if (!fast()) quickType(li.querySelector('span'), 2.6); showPic(Math.min(k + 1, imgs.length - 1)); fill.style.width = Math.round((k + 1) / B * 100) + '%'; timer = setTimeout(step, fast() ? 80 : 1100 + li.textContent.length * 36); };
    const start = () => { clearTimeout(timer); k = -1; paused = false; finished = false; [h1, sub, lead].forEach((n) => n && n.classList.remove('on')); lis.forEach((li) => { li.classList.remove('on'); li.querySelector('span').dataset.typed = ''; }); imgs.forEach((n) => n.classList.remove('in')); pb.disabled = false; pb.textContent = '⏸'; note.textContent = 'Playing'; bar.classList.remove('ready'); bar.innerHTML = '<span></span>';
      setTimeout(() => { h1.classList.add('on'); sub && sub.classList.add('on'); lead && lead.classList.add('on'); showPic(0); }, 80); timer = setTimeout(step, fast() ? 120 : 1500); };
    pb.onclick = () => { if (finished) return; paused = !paused; pb.textContent = paused ? '▶' : '⏸'; note.textContent = paused ? 'Paused' : 'Playing'; if (paused) clearTimeout(timer); else { k = Math.max(-1, k - 1); step(); } };
    ctrl.querySelector('.vb-re').onclick = start; start();
    return { advance: () => { if (!finished) { finish(); return true; } return false; } };
  };
})();
