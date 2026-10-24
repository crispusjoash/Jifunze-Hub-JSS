// engine9.js: tool diagrams for explore pages (img.tool = hammer|screwdriver|spanner|pliers|gclamp|rack) and a budget / pricing page (kinds.budget).
(function () {
  const W = 520, H = 400, f = (x, y) => ({ x: x / W, y: y / H }), S = '#24113D', STEEL = '#cfd3dc', WOOD = '#e1b36b';
  const T = (x, y, s, c = '') => `<text class="dg-t ${c}" x="${x}" y="${y}">${s}</text>`;
  const frame = (inner) => `<rect x="4" y="4" width="512" height="392" rx="12" fill="#fffaf0" stroke="${S}" stroke-width="3"/>${inner}`;
  const thick = (x1, y1, x2, y2, col, w) => `<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${S}" stroke-width="${w + 6}" stroke-linecap="round"/><line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${col}" stroke-width="${w}" stroke-linecap="round"/>`;

  const tools = {
    hammer() {
      let g = `<rect x="240" y="166" width="40" height="214" rx="16" fill="${WOOD}" stroke="${S}" stroke-width="3"/>${[200, 214, 228, 242].map((y) => `<line x1="244" y1="${y}" x2="276" y2="${y}" stroke="#b9854a" stroke-width="2"/>`).join('')}`;
      g += `<path d="M176,112 H342 a6,6 0 0 1 6,6 V166 a6,6 0 0 1 -6,6 H176Z" fill="${STEEL}" stroke="${S}" stroke-width="3"/><rect x="348" y="102" width="30" height="80" rx="9" fill="#b7bcc8" stroke="${S}" stroke-width="3"/>`;
      g += `<path d="M176,112 Q116,112 78,184 L98,190 Q126,146 176,152Z" fill="${STEEL}" stroke="${S}" stroke-width="3"/><path d="M92,170 L112,142" stroke="${S}" stroke-width="2.5"/>`;
      g += T(386, 150, 'face') + T(40, 218, 'claw') + T(290, 280, 'handle') + T(190, 100, 'head');
      return { g, at: { face: f(363, 142), claw: f(112, 160), head: f(262, 142), handle: f(260, 270), butt: f(260, 366) } };
    },
    screwdriver() {
      let g = `<rect x="30" y="140" width="160" height="110" rx="38" fill="#E8A42B" stroke="${S}" stroke-width="3"/>${[60, 80, 100, 120, 140].map((x) => `<line x1="${x}" y1="152" x2="${x}" y2="238" stroke="#b8780a" stroke-width="3"/>`).join('')}`;
      g += `<rect x="190" y="165" width="26" height="60" fill="#8a8a96" stroke="${S}" stroke-width="3"/><rect x="216" y="188" width="206" height="14" fill="${STEEL}" stroke="${S}" stroke-width="3"/><polygon points="422,188 462,180 462,210 422,202" fill="#b7bcc8" stroke="${S}" stroke-width="3"/>`;
      g += `<circle cx="150" cy="320" r="48" fill="${STEEL}" stroke="${S}" stroke-width="3"/><rect x="104" y="314" width="92" height="12" fill="${S}" transform="rotate(-20 150 320)"/><circle cx="350" cy="320" r="48" fill="${STEEL}" stroke="${S}" stroke-width="3"/><path d="M350,282 V358 M312,320 H388" stroke="${S}" stroke-width="11"/>`;
      g += T(90, 130, 'handle') + T(300, 176, 'shaft') + T(396, 168, 'tip') + T(80, 386, 'slotted (flat) screw') + T(290, 386, 'cross-head screw');
      return { g, at: { handle: f(100, 195), shaft: f(320, 195), tip: f(442, 195), slotted: f(150, 320), cross: f(350, 320) } };
    },
    spanner() {
      let g = thick(150, 200, 372, 200, STEEL, 34);
      g += `<circle cx="110" cy="200" r="66" fill="${STEEL}" stroke="${S}" stroke-width="3"/><rect x="26" y="184" width="76" height="32" fill="#fffaf0"/><line x1="26" y1="184" x2="102" y2="184" stroke="${S}" stroke-width="3"/><line x1="26" y1="216" x2="102" y2="216" stroke="${S}" stroke-width="3"/><polygon points="132,174 150,200 132,226 100,226 100,174" fill="#8a8a96" stroke="${S}" stroke-width="3"/>`;
      g += `<circle cx="430" cy="200" r="54" fill="${STEEL}" stroke="${S}" stroke-width="3"/><polygon points="430,168 458,184 458,216 430,232 402,216 402,184" fill="#fffaf0" stroke="${S}" stroke-width="3"/>`;
      g += T(70, 108, 'open end') + T(240, 160, 'handle') + T(396, 124, 'ring end') + T(110, 300, 'The jaws fit the sides of a nut.') + T(110, 322, 'Use the size that fits snugly.');
      return { g, at: { jaws: f(60, 160), open: f(46, 200), nut: f(124, 200), handle: f(262, 200), ring: f(430, 158), hex: f(430, 200) } };
    },
    pliers() {
      let g = thick(100, 150, 470, 280, STEEL, 26) + thick(100, 256, 470, 126, STEEL, 26);
      g += thick(360, 252, 468, 279, '#d6453d', 28) + thick(360, 130, 468, 126, '#d6453d', 28).replace(/x1="360" y1="130" x2="468" y2="126"/g, 'x1="372" y1="154" x2="468" y2="126"');
      g += `<circle cx="250" cy="203" r="20" fill="#8a8a96" stroke="${S}" stroke-width="3"/><circle cx="250" cy="203" r="6" fill="${S}"/>`;
      g += [118, 136, 154, 172].map((x) => `<line x1="${x}" y1="${150 + (x - 100) * 0.351 + 14}" x2="${x + 8}" y2="${150 + (x - 100) * 0.351 + 20}" stroke="${S}" stroke-width="2.5"/>`).join('') + [118, 136, 154, 172].map((x) => `<line x1="${x}" y1="${256 - (x - 100) * 0.351 - 14}" x2="${x + 8}" y2="${256 - (x - 100) * 0.351 - 20}" stroke="${S}" stroke-width="2.5"/>`).join('');
      g += T(90, 130, 'jaws') + T(230, 250, 'pivot') + T(396, 232, 'handles') + T(180, 330, 'Pliers hold, bend and cut wire.');
      return { g, at: { jaws: f(140, 165), teeth: f(150, 232), cutter: f(222, 203), pivot: f(250, 203), handles: f(330, 164), grips: f(430, 140) } };
    },
    gclamp() {
      let g = `<path d="M178,120 H380 V152 H210 V338 H380 V370 H178Z" fill="${STEEL}" stroke="${S}" stroke-width="3" stroke-linejoin="round"/>`;
      g += `<rect x="332" y="60" width="16" height="250" fill="#b7bcc8" stroke="${S}" stroke-width="3"/>${[90, 106, 122, 138, 154].map((y) => `<line x1="332" y1="${y}" x2="348" y2="${y + 6}" stroke="${S}" stroke-width="2"/>`).join('')}<rect x="286" y="44" width="108" height="16" rx="8" fill="#d6453d" stroke="${S}" stroke-width="3"/><rect x="316" y="308" width="48" height="12" rx="4" fill="#8a8a96" stroke="${S}" stroke-width="3"/><rect x="316" y="338" width="48" height="12" rx="3" fill="#8a8a96" stroke="${S}" stroke-width="3"/><rect x="304" y="322" width="72" height="16" fill="${WOOD}" stroke="${S}" stroke-width="3"/>`;
      g += T(80, 240, 'frame') + T(404, 54, 'handle') + T(404, 200, 'screw') + T(392, 322, 'swivel pad') + T(392, 360, 'fixed jaw');
      return { g, at: { frame: f(194, 240), handle: f(340, 52), screw: f(340, 200), pad: f(340, 314), jaw: f(340, 344), work: f(340, 330) } };
    },
    rack() {
      const x = 70, y = 140, w = 250, h = 190, d = 150, o = OB.off(45, OB.len('cabinet', d)), pr = OB.prism(OB.shapes.box(x, y, w, h), o);
      let g = OB.block(pr);
      [1, 2].forEach((k) => { const yy = y + (h * k) / 3; g += `<rect x="${x}" y="${yy - 5}" width="${w}" height="10" fill="#d9a35a" stroke="${S}" stroke-width="2.5"/><line x1="${x + w}" y1="${yy - 5}" x2="${x + w + o.x}" y2="${yy - 5 + o.y}" stroke="${S}" stroke-width="2"/>`; });
      g += `<rect x="${x + 8}" y="${y + h}" width="22" height="16" fill="#8c5a20" stroke="${S}" stroke-width="2.5"/><rect x="${x + w - 30}" y="${y + h}" width="22" height="16" fill="#8c5a20" stroke="${S}" stroke-width="2.5"/>`;
      [[x + 14, y + 14], [x + w - 14, y + 14], [x + 14, y + h - 14], [x + w - 14, y + h - 14]].forEach(([a, b]) => { g += `<circle cx="${a}" cy="${b}" r="3.5" fill="${S}"/>`; });
      g += `<line class="o-dim" x1="${x - 16}" y1="${y}" x2="${x - 16}" y2="${y + h}"/><line class="o-dim" x1="${x}" y1="${y + h + 34}" x2="${x + w}" y2="${y + h + 34}"/>` + T(x + 80, y + h + 52, 'oblique sketch (cabinet, 45°)', '') + T(x - 12, y + h / 2, 'H', 'c');
      return { g, at: { top: f(x + w * 0.5 + o.x / 2, y + o.y / 2 + 3), side: f(x + w + o.x * 0.5, y + h * 0.5 + o.y * 0.5), shelf: f(x + w * 0.5, y + (h * 1) / 3), front: f(x + w * 0.5, y + h * 0.18), nails: f(x + 14, y + 14), feet: f(x + 19, y + h + 8), depth: f(x + w + o.x * 0.9, y + o.y * 0.9) } };
    },
  };

  const prev = kinds.explore;
  kinds.explore = (p, v, api) => {
    const I = p.img || {}; if (!I.tool || !tools[I.tool]) return prev(p, v, api);
    const d = tools[I.tool](); const html = OB.svg(W, H, frame(d.g), 'big');
    return prev({ ...p, img: { html }, parts: p.parts.map((pt) => (pt.at ? { ...pt, x: d.at[pt.at].x, y: d.at[pt.at].y } : pt)) }, v, api);
  };

  // ---------- budget and pricing page
  // p = { title, goal, items:[{id,name,unit,price}], needs:{id:qty}, profit:25 }
  kinds.budget = (p, v, api) => {
    const { a, pn } = activity(p, v, p.title, ''); a.remove(); pn.style.cssText = 'left:14px;top:10px;width:986px;max-height:487px;padding:8px 14px';
    pn.querySelector('p') && pn.querySelector('p').remove();
    const q = {}; p.items.forEach((i) => { q[i.id] = 0; }); let solved = false, tries = 0;
    pn.insertAdjacentHTML('beforeend', `<div class="vgoal">${p.goal}</div><div class="bgrid"><div class="btable"><div class="bh"><span>Material</span><span>Unit price (KES)</span><span>Quantity</span><span>Cost (KES)</span></div></div><div class="bside"><div class="bbill"><b>Materials cost</b><div class="bbig" id="bcost">0</div></div><div class="bstep"><b>Selling price</b><p>Add a profit of <b>${p.profit}%</b> to the materials cost. Round to the nearest shilling.</p><input class="bin2" type="number" min="0" placeholder="KES"><button class="bchk">Check</button></div><div class="vmsg"></div></div></div>`);
    const tbl = pn.querySelector('.btable'), cost = pn.querySelector('#bcost'), msg = pn.querySelector('.vmsg'), inp = pn.querySelector('.bin2');
    const total = () => p.items.reduce((s, i) => s + i.price * q[i.id], 0), show = (ok, t) => { msg.className = 'vmsg ' + (ok ? 'good' : 'bad'); msg.textContent = t; };
    p.items.forEach((i) => { const r = el('div', 'br', `<span><b>${esc(i.name)}</b><small>${esc(i.unit)}</small></span><span>${i.price}</span><span class="bq"><button data-d="-1">−</button><i>0</i><button data-d="1">+</button></span><span class="bc">0</span>`); tbl.append(r);
      r.querySelectorAll('button').forEach((b) => { b.onclick = () => { q[i.id] = Math.max(0, Math.min(30, q[i.id] + +b.dataset.d)); r.querySelector('i').textContent = q[i.id]; r.querySelector('.bc').textContent = q[i.id] * i.price; cost.textContent = total(); sfx.play('click'); }; }); });
    const needOK = () => p.items.every((i) => q[i.id] === (p.needs[i.id] || 0)), expected = () => Math.round(total() * (1 + p.profit / 100));
    pn.querySelector('.bchk').onclick = () => { tries++; if (solved) return;
      if (!needOK()) { const wrong = p.items.find((i) => q[i.id] !== (p.needs[i.id] || 0)); show(false, `Check the bill of materials again. For example, the plan needs ${p.needs[wrong.id] || 0} of "${wrong.name}", but you have ${q[wrong.id]}.`); sfx.play('bad'); return; }
      const v2 = +inp.value; if (!inp.value || Math.abs(v2 - expected()) > 1) { show(false, `The materials cost ${total()}. A ${p.profit}% profit is ${Math.round(total() * p.profit / 100)}, so the price is cost + profit. Try again.`); sfx.play('bad'); return; }
      solved = true; show(true, `Correct! Materials KES ${total()} + ${p.profit}% profit = KES ${expected()}.`); sfx.play('cheer'); confetti(pn.closest('.scene')); api.record(tries <= 2); api.unlock(); };
    window.__budget = { set: (m) => { Object.keys(q).forEach((k) => { q[k] = m[k] || 0; }); [...tbl.querySelectorAll('.br')].forEach((r, n) => { const i = p.items[n]; r.querySelector('i').textContent = q[i.id]; r.querySelector('.bc').textContent = q[i.id] * i.price; }); cost.textContent = total(); }, price: (x) => { inp.value = x; pn.querySelector('.bchk').click(); }, get solved() { return solved; }, expected, msg: () => msg.textContent };
    return { gate: true };
  };
})();
