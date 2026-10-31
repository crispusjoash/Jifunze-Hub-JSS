// Arabic runs are drawn larger than the surrounding Latin text (Arabic glyphs look small at the same font size).
(() => {
  const AR = /[؀-ۿݐ-ݿ]+(?:[‌‏ ]+[؀-ۿݐ-ݿ]+)*/g, HAS = /[؀-ۿ]/;
  const st = document.createElement('style'); st.textContent = '.arx{font-size:1.38em;line-height:1;font-family:"Segoe UI","Noto Naskh Arabic","Traditional Arabic",serif}'; document.head.appendChild(st);
  function wrap(n) {
    if (!n.nodeValue || !HAS.test(n.nodeValue)) return; const p = n.parentNode; if (!p || p.closest && p.closest('.arx,script,style,textarea,input')) return;
    const t = n.nodeValue, f = document.createDocumentFragment(); let last = 0, m; AR.lastIndex = 0;
    while ((m = AR.exec(t))) { if (m.index > last) f.appendChild(document.createTextNode(t.slice(last, m.index))); const s = document.createElement('span'); s.className = 'arx'; s.textContent = m[0]; f.appendChild(s); last = m.index + m[0].length; }
    if (last < t.length) f.appendChild(document.createTextNode(t.slice(last))); p.replaceChild(f, n);
  }
  function scan(root) { const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT), L = []; while (w.nextNode()) L.push(w.currentNode); L.forEach(wrap); }
  // wait until an element has stopped changing (the cards type their text in), so that no running animation loses its text node
  const timers = new Map();
  function later(el) { if (!el || el.nodeType !== 1) return; clearTimeout(timers.get(el)); timers.set(el, setTimeout(() => { timers.delete(el); if (el.isConnected && HAS.test(el.textContent)) scan(el); }, 900)); }
  new MutationObserver((ms) => { for (const m of ms) { if (m.type === 'characterData') later(m.target.parentNode); else if (m.addedNodes.length) later(m.target.nodeType === 1 ? m.target : m.target.parentNode); } })
    .observe(document.documentElement, { childList: true, subtree: true, characterData: true });
})();
