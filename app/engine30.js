// engine30.js: shared maths / science typesetting. One normaliser turns plain-text notation into one marker form, which is then
//   (a) typeset as real HTML in every page (stacked fractions, superscripts, subscripts, roots, matrices, chemical formulas, arrows), and
//   (b) drawn by the chalkboard canvas (engine28 uses window.ictlNorm before its own parser).
// Notation handled: x^2  x^{n+1}  10^-3  x_1  a_{13}  \f{3|4}  3/4  C6H12O6  Ca(OH)2  Na+  SO4 2-  ->  <=>  <=  >=  !=  sqrt(x)  (2 3 ; 1 4)
//   m2 / cm3 (units)  1 : 50 000 (ratios)  3 x 4  -5  8 - 3 = 5  30 deg C.   Idempotent: converted text nodes are never processed again.
// The visible text always keeps the original characters (hidden marker spans), so textContent comparisons in the games still work.
(function () {
  const ELS = new Set('H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr Rb Sr Ag Sn I Xe Ba Au Hg Pb U'.split(' '));
  const DIATOMIC = new Set(['H2', 'O2', 'N2', 'F2', 'Cl2', 'Br2', 'I2', 'O3']);
  const SUP = { '0': '⁰', '1': '¹', '2': '²', '3': '³', '4': '⁴', '5': '⁵', '6': '⁶', '7': '⁷', '8': '⁸', '9': '⁹', '-': '⁻', '−': '⁻', '+': '⁺' };
  const SUB = { '0': '₀', '1': '₁', '2': '₂', '3': '₃', '4': '₄', '5': '₅', '6': '₆', '7': '₇', '8': '₈', '9': '₉' };
  const M = '−';

  const formulaOK = (tok) => {
    const parts = tok.match(/[A-Z][a-z]?|\d+|\(|\)/g); if (!parts || parts.join('') !== tok) return false;
    let depth = 0, digits = 0, els = 0;
    for (const p of parts) { if (p === '(') depth++; else if (p === ')') { if (--depth < 0) return false; } else if (/^\d+$/.test(p)) digits++; else { if (!ELS.has(p)) return false; els++; } }
    if (depth !== 0 || !digits) return false;
    if (els === 1 && !tok.includes('(') && !DIATOMIC.has(tok)) return false;      // A4, G8, B2 are labels, not chemistry
    return true;
  };

  // plain text -> marker text
  function norm(s) {
    let t = String(s);
    // Legacy indexed radicals are roots, not an exponent followed by a root.
    t = t.replace(/\^(?:\{3\}|3)\s*√/g, '∛');
    t = t.replace(/\x0c\{/g, '\\f{');
    t = t.replace(/<=>|<->/g, '⇌').replace(/-->|->/g, '→').replace(/<=/g, '≤').replace(/>=/g, '≥').replace(/!=/g, '≠');
    t = t.replace(/\bsqrt\(([^)]*)\)/g, '√($1)');
    // chemical formulas: subscripts, ion charges
    t = t.replace(/(?<![A-Za-z_^{]|\d\.)((?:[A-Z][a-z]?\d*|\((?:[A-Z][a-z]?\d*)+\)\d*)+)(?![A-Za-z0-9_])/g, (m) => formulaOK(m) ? m.replace(/(?<=[A-Za-z)])(\d+)/g, '_{$1}') : m);
    t = t.replace(/(?<![A-Za-z0-9])(Na|Li|Ag|Cl|Br|OH|NH4|NO3|SO4|CO3|HCO3|PO4|H|K)(?:_\{(\d)\})?\^?([+−-])(?![A-Za-z0-9+−-])/g, (m, a, d, sg) => { if (a === 'Cl' || a === 'Br' || a === 'OH' || a === 'NO3' || a === 'SO4' || a === 'CO3' || a === 'HCO3' || a === 'PO4') return a.replace(/(\d)/g, '_{$1}') + '^{' + (sg === '+' ? '+' : M) + '}'; return a + '^{' + (sg === '+' ? '+' : M) + '}'; });
    t = t.replace(/(?<![A-Za-z0-9])(Mg|Ca|Zn|Fe|Cu|Pb|Ba|Al)\^?(\d)([+−-])(?![A-Za-z0-9])/g, (m, a, d, sg) => a + '^{' + d + (sg === '+' ? '+' : M) + '}');
    t = t.replace(/((?:SO|CO|PO)_\{\d\}) (\d)([+−-])(?![A-Za-z0-9])/g, (m, a, d, sg) => a + '^{' + d + (sg === '+' ? '+' : M) + '}');
    // units
    t = t.replace(/(?<=[\d\s)])(mm|cm|dm|km|m)([23])(?![A-Za-z0-9])/g, '$1^$2');
    t = t.replace(/\/(s|m|cm|dm|min|h)([23])(?![A-Za-z0-9])/g, '/$1^$2');
    // numeric fractions (never dates, years, or ids)
    t = t.replace(/(?<![\w./\\{|])(\d{1,6})\/(\d{1,6})(?![\w/}|])/g, (m, a, b) => (a.length === 4 && +a >= 1900 && b.length <= 2) ? m : '\\f{' + a + '|' + b + '}');
    // minus, times, degrees
    t = t.replace(/(^|[\s(=,])-(?=\d)/g, '$1' + M);
    if (/[=+×÷]|\?\s*$/.test(t)) t = t.replace(/(?<=[\d)}]) - (?=[\d(])/g, ' ' + M + ' ');
    t = t.replace(/(?<=\d) [x*] (?=\d)/g, ' × ').replace(/(?<=\d)\*(?=\d)/g, '×');
    t = t.replace(/(\d)\s?deg(?:rees)?\s?C\b/g, '$1°C');
    // keep thousands groups and ratios together
    for (let k = 0; k < 3; k++) t = t.replace(/(\d)[ ](\d{3})(?!\d)/g, '$1 $2');
    t = t.replace(/(\d) : (\d)/g, '$1 : $2');
    return t;
  }

  const hh = (tag, cls, txt) => { const e = document.createElement(tag); if (cls) e.className = cls; if (txt != null) e.textContent = txt; return e; };
  const mark = (e, txt) => { const h = hh('span', 'mh', txt); e.prepend(h); return e; };
  const rootOf = (body) => body;
  // marker text -> DocumentFragment (null when nothing needs typesetting)
  const TOK = /\\f\{([^|}]*)\|([^}]*)\}|(?<=[A-Za-z0-9)\]}])\^(\{[^}]*\}|[−-]?\d+|[a-z](?![a-z]))|(?<=[A-Za-z0-9)\]}])_(\{[^}]*\}|\d+)|[√∛](\((?:[^()]|\([^()]*\))*\)|\\f\{[^|}]*\|[^}]*\}|\d+(?:\.\d+)?|[a-z])|\(([^()]*;[^()]*)\)/g;
  function typesetText(s) {
    const t = norm(s); if (t === s && !/[\^_\\]/.test(t) && !/[√∛;]/.test(t)) return null;
    // Radicands can contain fractions and powers. Each recursive call needs
    // its own token cursor so the following terms are still processed once.
    const tokens = new RegExp(TOK.source, TOK.flags), frag = document.createDocumentFragment(); let last = 0, any = t !== s, m;
    const text = (x) => { if (x) frag.append(document.createTextNode(x)); };
    while ((m = tokens.exec(t))) {
      let node = null;
      if (m[1] !== undefined) { node = hh('span', 'mj mfr'); node.append(hh('span', 'mn', m[1]), hh('span', 'mh', '/'), hh('span', 'md', m[2])); }
      else if (m[3] !== undefined) { node = hh('sup', 'mj'); node.append(hh('span', 'mh', '^'), document.createTextNode(m[3].replace(/^\{|\}$/g, '').replace(/^-/, M))); }
      else if (m[4] !== undefined) { node = hh('sub', 'mj'); node.append(hh('span', 'mh', '_'), document.createTextNode(m[4].replace(/^\{|\}$/g, ''))); }
      else if (m[5] !== undefined) { const body = m[5].replace(/^\(|\)$/g, ''), radicand = hh('span', 'mov'); radicand.append(typesetText(body) || document.createTextNode(body)); node = hh('span', 'mj msq'); node.append(hh('span', 'mroot', m[0][0]), radicand); }
      else if (m[6] !== undefined) {
        const rows = m[6].split(';').map((r) => r.trim().split(/\s+/).filter(Boolean)), ok = rows.length >= 2 && rows.every((r) => r.length && r.length <= 4 && r.every((c) => /^[−+-]?\d*\.?\d*[a-z]?$/.test(c) && c !== '' && c !== M && c !== '-'));
        if (ok) { node = hh('span', 'mj mmat'); const tb = hh('table'); rows.forEach((r) => { const tr = hh('tr'); r.forEach((c) => tr.append(hh('td', '', c))); tb.append(tr); }); node.append(hh('span', 'mh', m[0]), tb); }
      }
      if (node) { text(t.slice(last, m.index)); frag.append(node); last = m.index + m[0].length; any = true; }
    }
    if (!any) return null; text(t.slice(last)); return frag;
  }

  const done = new WeakSet(), SKIP = 'script,style,textarea,input,svg,.mj,[data-nomath],.kp-caret';
  function typeset(root) {
    if (!root) return; if (root.nodeType === 3) { one(root); return; }
    if (root.nodeType !== 1 || (root.closest && root.closest(SKIP))) return;
    const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, { acceptNode: (n) => (n.parentElement && n.parentElement.closest(SKIP)) ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT }), list = [];
    while (w.nextNode()) list.push(w.currentNode); list.forEach(one);
  }
  function one(n) {
    if (done.has(n) || !n.parentNode || n.nodeValue.length < 2) return; done.add(n);
    if (n.parentElement && n.parentElement.closest(SKIP)) return;
    const f = typesetText(n.nodeValue); if (!f) return;
    f.childNodes.forEach((c) => { if (c.nodeType === 3) done.add(c); });
    n.parentNode.replaceChild(f, n);
  }

  // plain readable Unicode (for iframes and canvas-only places): x^2 -> x², H_{2}O -> H₂O, \f{3|4} -> 3/4
  const uni = (s) => norm(s).replace(/\\f\{([^|}]*)\|([^}]*)\}/g, '$1/$2').replace(/\^\{?([−+-]?\d+)\}?/g, (m, d) => [...d].map((c) => SUP[c] || c).join('')).replace(/_\{?(\d+)\}?/g, (m, d) => [...d].map((c) => SUB[c] || c).join('')).replace(/\^\{([^}]*)\}/g, '^($1)');

  window.ictlNorm = norm; window.ictlUni = uni; window.ictlTypeset = typeset;
  if (window.ictl) { window.ictl.mathNorm = norm; window.ictl.typeset = typeset; window.ictl.uni = uni; }
  const start = () => {
    typeset(document.body);
    new MutationObserver((ms) => { for (const m of ms) m.addedNodes.forEach((n) => { if (n.nodeType === 1 || n.nodeType === 3) typeset(n); }); }).observe(document.body, { childList: true, subtree: true });
  };
  if (document.body) start(); else addEventListener('DOMContentLoaded', start);
})();
