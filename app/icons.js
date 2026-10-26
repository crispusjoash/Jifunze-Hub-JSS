// icons.js: no emoji anywhere. Every emoji or symbol glyph that reaches the page (from code or content) is swapped for a drawn,
// single-colour SVG icon that takes the text colour. Unknown emoji are dropped. Loaded first; watches the whole document.
(function () {
  const P = {
    play: '<path d="M8 5v14l11-7z"/>', back: '<path d="M16 5v14L5 12z"/>', pause: '<path d="M7 5h4v14H7zM13 5h4v14h-4z"/>',
    replay: '<path d="M12 5a7 7 0 1 1-6.6 4.7l1.9.6A5 5 0 1 0 12 7v3L7.5 6 12 2z"/>',
    star: '<path d="M12 2.5l2.9 6 6.6.9-4.8 4.6 1.2 6.5L12 17.4l-5.9 3.1 1.2-6.5L2.5 9.4l6.6-.9z"/>',
    tick: '<path d="M9.2 16.6L4.6 12l-1.7 1.7 6.3 6.3L21.1 8.1l-1.7-1.7z"/>',
    cross: '<path d="M6.4 5L5 6.4 10.6 12 5 17.6 6.4 19 12 13.4 17.6 19 19 17.6 13.4 12 19 6.4 17.6 5 12 10.6z"/>',
    pencil: '<path d="M3 17.2V21h3.8L17.8 10l-3.8-3.8zM20.7 7.1a1 1 0 0 0 0-1.4l-2.4-2.4a1 1 0 0 0-1.4 0l-1.8 1.8 3.8 3.8z"/>',
    heart: '<path d="M12 21l-1.4-1.3C5.4 15 2 11.9 2 8.1 2 5 4.4 2.6 7.5 2.6c1.7 0 3.4.8 4.5 2.1 1.1-1.3 2.8-2.1 4.5-2.1C19.6 2.6 22 5 22 8.1c0 3.8-3.4 6.9-8.6 11.6z"/>',
    heart0: '<path d="M16.5 2.6c-1.7 0-3.4.8-4.5 2.1-1.1-1.3-2.8-2.1-4.5-2.1C4.4 2.6 2 5 2 8.1c0 3.8 3.4 6.9 8.6 11.6L12 21l1.4-1.3C18.6 15 22 11.9 22 8.1 22 5 19.6 2.6 16.5 2.6zm-4.4 15.6l-.1.1-.1-.1C7.1 13.9 4 11.1 4 8.1 4 6.1 5.5 4.6 7.5 4.6c1.5 0 3 1 3.6 2.4h1.9c.5-1.4 2-2.4 3.5-2.4 2 0 3.5 1.5 3.5 3.5 0 3-3.1 5.8-7.9 10.1z"/>',
    bulb: '<path d="M9 21h6v-1H9zm3-19a7 7 0 0 0-4 12.7V17a1 1 0 0 0 1 1h6a1 1 0 0 0 1-1v-2.3A7 7 0 0 0 12 2z"/>',
    sound: '<path d="M3 9v6h4l5 5V4L7 9zm13.5 3A4.5 4.5 0 0 0 14 8v8a4.5 4.5 0 0 0 2.5-4zM14 3.2v2.1a7 7 0 0 1 0 13.4v2.1a9 9 0 0 0 0-17.6z"/>',
    mute: '<path d="M16.5 12A4.5 4.5 0 0 0 14 8v2.2l2.5 2.5V12zM19 12a7 7 0 0 1-.5 2.6l1.5 1.5A9 9 0 0 0 14 3.2v2.1A7 7 0 0 1 19 12zM4.3 3L3 4.3 7.7 9H3v6h4l5 5v-6.7l4.3 4.3a7 7 0 0 1-2.3 1.2v2.1a9 9 0 0 0 3.7-1.8l2 2 1.3-1.3zM12 4L9.9 6.1 12 8.2z"/>',
    print: '<path d="M19 8H5a3 3 0 0 0-3 3v6h4v4h12v-4h4v-6a3 3 0 0 0-3-3zm-3 11H8v-5h8zm3-7a1 1 0 1 1 0-2 1 1 0 0 1 0 2zM18 3H6v4h12z"/>',
    book: '<path d="M21 5c-1.1-.4-2.3-.5-3.5-.5-1.9 0-4 .4-5.5 1.5-1.5-1.1-3.6-1.5-5.5-1.5S2.5 4.9 1 6v14.6c1.5-1.1 3.6-1.5 5.5-1.5s4 .4 5.5 1.5c1.5-1.1 3.6-1.5 5.5-1.5 1.2 0 2.4.1 3.5.5zm0 13.5c-1.1-.3-2.3-.5-3.5-.5-1.7 0-4.1.6-5.5 1.5V8c1.4-.9 3.8-1.5 5.5-1.5 1.2 0 2.4.2 3.5.5z"/>',
  };
  const MAP = { '◀': 'back', '▶': 'play', '⏵': 'play', '⏸': 'pause', '↻': 'replay', '⟳': 'replay', '★': 'star', '⭐': 'star', '✓': 'tick', '✔': 'tick', '✅': 'tick',
    '✘': 'cross', '✗': 'cross', '❌': 'cross', '✕': 'cross', '✎': 'pencil', '✏': 'pencil', '♥': 'heart', '❤': 'heart', '♡': 'heart0',
    '\u{1F4A1}': 'bulb', '\u{1F50A}': 'sound', '\u{1F509}': 'sound', '\u{1F507}': 'mute', '\u{1F5A8}': 'print', '\u{1F4D6}': 'book', '\u{1F4DA}': 'book' };
  const RX = /[◀▶⏵⏸↻⟳★⭐✓✔✅✘✗❌✕✎✏♥❤♡]|\p{Extended_Pictographic}/gu;
  const svg = (k) => `<svg class="ic ic-${k}" viewBox="0 0 24 24" aria-hidden="true">${P[k]}</svg>`;
  const SKIP = new Set(['SCRIPT', 'STYLE', 'TEXTAREA', 'TITLE', 'text', 'tspan', 'textPath']);
  const fix = (tn) => {
    const s = tn.nodeValue; if (!s || !RX.test(s)) return; RX.lastIndex = 0; const par = tn.parentNode; if (!par || SKIP.has(par.nodeName)) return;
    const html = s.replace(/[&<>]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;' }[c])).replace(RX, (c) => (MAP[c] ? svg(MAP[c]) : '©®™'.includes(c) ? c : '')).replace(/️|︎/g, '');
    const t = document.createElement('template'); t.innerHTML = html; par.replaceChild(t.content, tn);
  };
  const scan = (root) => { if (root.nodeType === 3) return fix(root); if (root.nodeType !== 1 || SKIP.has(root.nodeName)) return; const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT); const list = []; while (w.nextNode()) list.push(w.currentNode); list.forEach(fix); };
  const start = () => { scan(document.body); new MutationObserver((ms) => ms.forEach((m) => { if (m.type === 'characterData') fix(m.target); else m.addedNodes.forEach(scan); })).observe(document.body, { childList: true, subtree: true, characterData: true }); };
  if (document.body) start(); else document.addEventListener('DOMContentLoaded', start);
  window.ICON = svg;
})();
