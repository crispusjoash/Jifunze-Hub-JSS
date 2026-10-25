// engine13.js: slide-style notes (PowerPoint style, like the Fusion lessons). A notes page that carries p.cuts renders as a slide:
// title bar, bullets that build one at a time and stay on the slide, and cut-out pictures that pop in on the right as their point is reached.
// p.cuts = [{ img: 'hammer', at: 0, label: 'claw hammer' }]  (images are art/web/cut/<img>.png, background removed)
(function () {
  const prev = kinds.notes, COLS = ['#6B3FA0', '#E8A42B', '#2f5fc0', '#0f8b8d', '#F26B3A', '#2e9e5b'];
  kinds.notes = (p, v, api) => {
    if (!p.cuts || !p.cuts.length) return prev(p, v, api);
    const sc = el('div', 'scene slide'); v.append(sc); const N = p.bullets.length, fast = () => !!window.ictlFast;
    const head = el('div', 'sl-head', `<span class="sl-title">${p.title}</span>`), list = el('ol', 'sl-list'), pics = el('div', 'sl-pics sl-n' + Math.min(p.cuts.length, 6));
    p.bullets.forEach((b, i) => list.append(el('li', 'sl-item', `<i style="--c:${COLS[i % COLS.length]}">${i + 1}</i><span>${b}</span>`)));
    const nodes = p.cuts.map((c) => { const n = el('figure', 'sl-cut', `<img src="${ART.cut(c.img)}" alt="" draggable="false">${c.label ? `<figcaption>${esc(c.label)}</figcaption>` : ''}`); pics.append(n); return n; });
    const bar = el('div', 'vbar2 sl-bar', '<button class="vb-play" title="Pause / play">⏸</button><button class="vb-re" title="Replay">↻</button><div class="vb-track"><i></i></div><span class="vb-note">Playing</span>');
    sc.append(head, list, pics, bar);
    const items = [...list.children], fill = bar.querySelector('.vb-track i'), pb = bar.querySelector('.vb-play'), note = bar.querySelector('.vb-note');
    let k = -1, timer = null, paused = false, finished = false;
    const show = (level, cur) => { items.forEach((li, i) => { li.classList.toggle('on', i <= level); li.classList.toggle('cur', cur && i === level); }); nodes.forEach((n, i) => { const at = p.cuts[i].at || 0; n.classList.toggle('in', at <= level); n.classList.toggle('new', cur && at === level); }); fill.style.width = Math.round(((level + 1) / N) * 100) + '%'; };
    const finishAll = () => { finished = true; clearTimeout(timer); show(N - 1, false); pb.textContent = '▶'; pb.disabled = true; note.textContent = 'All the points'; };
    const step = () => { if (paused || finished) return; k++; if (k >= N) return finishAll(); show(k, true); sfx.play('click'); const li = items[k].querySelector('span'); if (!fast()) quickType(li, 2.4); const t = fast() ? 150 : 1400 + items[k].textContent.length * 38; timer = setTimeout(step, t); };
    const start = () => { clearTimeout(timer); k = -1; paused = false; finished = false; pb.disabled = false; pb.textContent = '⏸'; note.textContent = 'Playing'; items.forEach((li) => { const s = li.querySelector('span'); s.dataset.typed = ''; }); show(-1, false); timer = setTimeout(step, 600); };
    pb.onclick = () => { if (finished) return; paused = !paused; pb.textContent = paused ? '▶' : '⏸'; note.textContent = paused ? 'Paused' : 'Playing'; if (!paused) { k = Math.max(-1, k - 1); step(); } else clearTimeout(timer); };
    bar.querySelector('.vb-re').onclick = start; start();
    return { advance: () => { if (!finished) { finishAll(); return true; } return false; } };
  };
})();
