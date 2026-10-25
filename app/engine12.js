// engine12.js: illustrated notes. A notes page may carry p.scene = [{ s: symbolName, x, y, size, at: pointIndex, label }]. The symbols pop in on the stage
// as each point is reached (like Fusion's timeline reveals), the current point's symbols pulse, and all of them stay for the summary.
(function () {
  const prev = kinds.notes;
  kinds.notes = (p, v, api) => {
    const r = prev(p, v, api); if (!p.scene || !p.scene.length) return r;
    const sc = v.querySelector('.scene.presenting'); if (!sc) return r; sc.classList.add('scenepg');
    const layer = el('div', 'symlayer'); sc.insertBefore(layer, sc.querySelector('.ptitle'));
    const nodes = p.scene.map((it, i) => { const size = it.size || 100, n = el('div', 'sym', `${SYMS(it.s, size)}${it.label ? `<div class="symlabel">${esc(it.label)}</div>` : ''}`); n.style.left = (it.x - size / 2) + 'px'; n.style.top = (it.y - size / 2) + 'px'; n.style.width = size + 'px'; n.style.setProperty('--rot', (it.rot || 0) + 'deg'); n.style.setProperty('--d', (i % 4) * 0.12 + 's'); layer.append(n); return n; });
    const cap = sc.querySelector('.pcap'); let level = -1, all = false;
    const apply = () => nodes.forEach((n, i) => { const at = p.scene[i].at || 0, show = all || at <= level; n.classList.toggle('in', show); n.classList.toggle('cur', !all && at === level); });
    new MutationObserver(() => { const k = +cap.dataset.n - 1; if (k !== level) { level = k; all = false; apply(); } }).observe(cap, { attributes: true, attributeFilter: ['data-n'] });
    new MutationObserver(() => { const done = !!sc.querySelector('.psummary'); if (done !== all) { all = done; if (!done) level = -1; apply(); } }).observe(sc, { childList: true });
    apply(); return r;
  };
})();
