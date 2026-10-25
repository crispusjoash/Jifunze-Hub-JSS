// engine11.js: animated "how to" pages (kinds.action). p = { title, action: 'nail' | 'screw' | 'nut', steps: [string], hint }.
// A drawn demonstration plays step by step with the voice reading each step; Next step / Replay buttons; unlocks when every step has played.
(function () {
  const S = '#24113D', ns = 'http://www.w3.org/2000/svg', STEEL = '#cfd3dc', WOOD = '#e1b36b', ORANGE = '#e8742b';
  const sh = (t, a = '') => `<g ${a}>${t}</g>`;
  const rect = (x, y, w, h, f, r = 4) => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${f}" stroke="${S}" stroke-width="3"/>`;
  const label = (x, y, t) => `<text x="${x}" y="${y}" text-anchor="middle" style="font:700 14px 'Segoe UI';fill:${S}">${t}</text>`;
  // each action: setup svg and an array of step functions (els, done) that animate and call done when finished
  const scenes = {
    nail: {
      svg: `<rect x="40" y="290" width="440" height="70" rx="6" fill="${WOOD}" stroke="${S}" stroke-width="3"/><path d="M60 310 H150 M300 330 H440" stroke="#b9854a" stroke-width="3"/>
        <g id="nail" style="transform-box:fill-box"><rect x="256" y="200" width="8" height="90" fill="#9aa3b5" stroke="${S}" stroke-width="2.5"/><rect x="244" y="192" width="32" height="10" rx="3" fill="#b8bfce" stroke="${S}" stroke-width="2.5"/></g>
        <g id="fingers" opacity="0"><ellipse cx="300" cy="212" rx="22" ry="12" fill="#d9a07a" stroke="${S}" stroke-width="2.5"/><ellipse cx="226" cy="212" rx="22" ry="12" fill="#d9a07a" stroke="${S}" stroke-width="2.5"/></g>
        <g id="hammer" style="transform-origin:420px 90px"><rect x="400" y="86" width="36" height="170" rx="14" transform="rotate(0)" fill="${ORANGE}" stroke="${S}" stroke-width="3"/><rect x="330" y="40" width="130" height="50" rx="8" fill="${STEEL}" stroke="${S}" stroke-width="3"/><rect x="326" y="36" width="24" height="58" rx="6" fill="#b7bcc8" stroke="${S}" stroke-width="3"/></g>
        <g id="msg" opacity="0">${label(260, 150, '')}</g>${label(260, 385, 'Strike squarely with the face of the hammer')}`,
      steps: [
        (e, done) => { e.hammer.style.transform = 'rotate(60deg) translate(10px,-40px)'; e.fingers.setAttribute('opacity', 1); e.nail.style.transform = 'translateY(0)'; setTimeout(done, 1600); },
        (e, done) => { e.hammer.style.transform = ''; let n = 0; const tap = () => { e.hammer.animate([{ transform: 'rotate(-20deg) translate(0,0)' }, { transform: 'rotate(-62deg) translate(-12px,10px)' }, { transform: 'rotate(-20deg) translate(0,0)' }], { duration: 600, easing: 'ease-in-out' }); e.nail.animate([{ transform: `translateY(${n * 12}px)` }, { transform: `translateY(${n * 12 + 12}px)` }], { delay: 270, duration: 120, fill: 'forwards' }); n++; if (n < 3) setTimeout(tap, 700); else setTimeout(done, 900); }; tap(); },
        (e, done) => { e.fingers.setAttribute('opacity', 0); let n = 0; const base = 36; const hit = () => { e.hammer.animate([{ transform: 'rotate(40deg)' }, { transform: 'rotate(-75deg) translate(-14px,22px)', offset: .55 }, { transform: 'rotate(40deg)' }], { duration: 760, easing: 'ease-in' }); e.nail.animate([{ transform: `translateY(${base + n * 14}px)` }, { transform: `translateY(${base + n * 14 + 14}px)` }], { delay: 420, duration: 110, fill: 'forwards' }); n++; if (n < 4) setTimeout(hit, 880); else setTimeout(done, 1000); }; hit(); },
        (e, done) => { e.nail.animate([{ transform: 'translateY(92px)' }, { transform: 'translateY(96px)' }], { duration: 400, fill: 'forwards' }); e.hammer.animate([{ transform: 'rotate(40deg)' }, { transform: 'rotate(-75deg) translate(-14px,22px)', offset: .55 }, { transform: 'rotate(40deg)' }], { duration: 760 }); setTimeout(done, 1200); }]
    },
    screw: {
      svg: `<rect x="60" y="280" width="400" height="70" rx="6" fill="${WOOD}" stroke="${S}" stroke-width="3"/><path d="M80 305 H200 M300 325 H430" stroke="#b9854a" stroke-width="3"/>
        <g id="scr"><path d="M246 190 H274 V196 L270 300 L260 330 L250 300 L246 196 Z" fill="#9aa3b5" stroke="${S}" stroke-width="2.5"/><path d="M250 214 L270 222 M250 236 L270 244 M250 258 L270 266 M251 280 L269 287" stroke="${S}" stroke-width="2"/><rect x="236" y="176" width="48" height="16" rx="6" fill="#b8bfce" stroke="${S}" stroke-width="2.5"/><path d="M244 184 H276" stroke="${S}" stroke-width="3"/></g>
        <g id="drv"><rect x="254" y="30" width="12" height="150" fill="#c7ccd8" stroke="${S}" stroke-width="2.5"/><rect x="226" y="-20" width="68" height="86" rx="22" fill="#e8a42b" stroke="${S}" stroke-width="3"/><path d="M240 -6 V54 M260 -10 V58 M280 -6 V54" stroke="#b97d10" stroke-width="3"/></g>
        <path id="arc" d="M200 100 A60 40 0 1 1 330 100" fill="none" stroke="${S}" stroke-width="4" stroke-dasharray="8 8" opacity="0"/><polygon id="arch" points="330,100 316,88 322,108" fill="${S}" opacity="0"/>${label(260, 385, 'Turn clockwise to tighten')}`,
      steps: [
        (e, done) => { e.drv.style.transform = 'translateY(0)'; e.drv.animate([{ transform: 'translateY(-60px)' }, { transform: 'translateY(0)' }], { duration: 900, fill: 'forwards' }); setTimeout(done, 1500); },
        (e, done) => { e.arc.setAttribute('opacity', 1); e.arch.setAttribute('opacity', 1); e.scr.animate([{ transform: 'translateY(0)' }, { transform: 'translateY(40px)' }], { duration: 1400, fill: 'forwards' }); e.drv.animate([{ transform: 'translateY(0)' }, { transform: 'translateY(40px)' }], { duration: 1400, fill: 'forwards' }); setTimeout(done, 1900); },
        (e, done) => { e.scr.animate([{ transform: 'translateY(40px)' }, { transform: 'translateY(88px)' }], { duration: 1600, fill: 'forwards' }); e.drv.animate([{ transform: 'translateY(40px)' }, { transform: 'translateY(88px)' }], { duration: 1600, fill: 'forwards' }); setTimeout(done, 2100); },
        (e, done) => { e.drv.animate([{ transform: 'translateY(88px)' }, { transform: 'translateY(-70px)' }], { duration: 900, fill: 'forwards' }); setTimeout(done, 1400); }]
    },
    nut: {
      svg: `<rect x="70" y="250" width="380" height="40" rx="6" fill="#aab1c2" stroke="${S}" stroke-width="3"/><rect x="230" y="150" width="60" height="100" rx="6" fill="#9aa3b5" stroke="${S}" stroke-width="3"/>
        <g transform="translate(260 130)"><polygon id="nutp" points="-50,0 -25,-43 25,-43 50,0 25,43 -25,43" fill="#c0c6d4" stroke="${S}" stroke-width="3"/><circle r="22" fill="#fffaf0" stroke="${S}" stroke-width="3"/></g>
        <g id="sp" style="transform-origin:260px 130px"><rect x="300" y="112" width="160" height="36" rx="16" fill="#cfd3dc" stroke="${S}" stroke-width="3"/><g transform="translate(260 130)"><path fill-rule="evenodd" d="M-64,0 a64,64 0 1,0 128,0 a64,64 0 1,0 -128,0 Z M-54,0 L-27,-47 L27,-47 L54,0 L27,47 L-27,47 Z" fill="#cfd3dc" stroke="${S}" stroke-width="3"/></g></g>
        <path id="narc" d="M200 40 A70 70 0 0 1 320 40" fill="none" stroke="${S}" stroke-width="4" stroke-dasharray="8 8" opacity="0"/>${label(260, 385, 'Pull the spanner towards you')}`,
      steps: [
        (e, done) => { e.sp.animate([{ transform: 'rotate(40deg) translateX(60px)', opacity: 0 }, { transform: 'rotate(0)', opacity: 1 }], { duration: 1000, fill: 'forwards' }); setTimeout(done, 1500); },
        (e, done) => { e.narc.setAttribute('opacity', 1); e.sp.animate([{ transform: 'rotate(0)' }, { transform: 'rotate(40deg)' }], { duration: 1500, fill: 'forwards' }); e.nutp.animate([{ transform: 'rotate(0)' }, { transform: 'rotate(40deg)' }], { duration: 1500, fill: 'forwards' }); setTimeout(done, 2000); },
        (e, done) => { e.sp.animate([{ transform: 'rotate(40deg)' }, { transform: 'rotate(-5deg)' }, { transform: 'rotate(40deg)' }], { duration: 1500, fill: 'forwards' }); e.nutp.animate([{ transform: 'rotate(40deg)' }, { transform: 'rotate(80deg)' }], { duration: 1500, fill: 'forwards' }); setTimeout(done, 2000); },
        (e, done) => { e.sp.animate([{ transform: 'rotate(40deg)' }, { transform: 'rotate(0)' }], { duration: 800, fill: 'forwards' }); setTimeout(done, 1200); }]
    }
  };

  // ---- tween helper and two more demonstrations: ladder angle (1 in 4) and G-clamp
  const tween = (from, to, ms, fn, done) => { const t0 = performance.now(); const f = (t) => { const k = Math.min(1, (t - t0) / ms), e = k < .5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2; fn(from + (to - from) * e); if (k < 1) requestAnimationFrame(f); else done && done(); }; requestAnimationFrame(f); };
  const ladderPath = (x0, L = 300, wall = 440, ground = 330) => { const dx = wall - x0, h = Math.sqrt(Math.max(1, L * L - dx * dx)), tx = wall, ty = ground - h; const nx = (ty - ground) / L, ny = (wall - x0) / L; /* unit normal */ const w = 14; const rail = (o) => `M${x0 + o * (-nx) * 0 + o},${ground} L${tx + o},${ty}`; let r = ''; for (let i = 1; i < 9; i++) { const f = i / 9, X = x0 + dx * f, Y = ground - h * f; r += `M${X - 14},${Y} L${X + 14},${Y} `; } return { rails: rail(-14) + ' ' + rail(14), rungs: r, top: { x: tx, y: ty }, h }; };
  scenes.ladder = {
    svg: `<rect x="440" y="40" width="50" height="300" fill="#d9c7a5" stroke="${S}" stroke-width="3"/><rect x="30" y="330" width="460" height="40" fill="#8bbf6a" stroke="${S}" stroke-width="3"/>
      <path id="lrail" d="" fill="none" stroke="${S}" stroke-width="7" stroke-linecap="round"/><path id="lrung" d="" fill="none" stroke="#b9854a" stroke-width="5" stroke-linecap="round"/>
      <circle id="lman" cx="0" cy="0" r="12" fill="#e8a42b" stroke="${S}" stroke-width="3" opacity="0"/>
      <path id="lgap" d="M380 352 H440" stroke="${S}" stroke-width="3" opacity="0"/><text id="ltxt" x="410" y="364" text-anchor="middle" style="font:800 13px 'Segoe UI';fill:${S}" opacity="0">1 m</text>
      <text id="lmsg" x="260" y="28" text-anchor="middle" style="font:800 15px 'Segoe UI';fill:#c0392b"></text>`,
    init(e) { this.set(e, 405); }, set(e, x0) { const d = ladderPath(x0); e.lrail.setAttribute('d', d.rails); e.lrung.setAttribute('d', d.rungs); e.ladder = d; },
    steps: [
      (e, done) => { scenes.ladder.set(e, 410); e.lmsg.textContent = 'Too steep: it can tip backwards!'; e.lmsg.style.fill = '#c0392b'; tween(0, 1, 900, (k) => scenes.ladder.set(e, 410 + Math.sin(k * 18) * 4 * (1 - k)), () => setTimeout(done, 700)); },
      (e, done) => { e.lmsg.textContent = ''; tween(410, 355, 1300, (x) => scenes.ladder.set(e, x), () => { e.lmsg.style.fill = '#1f7a45'; e.lmsg.textContent = 'Correct: 1 m out for every 4 m up'; e.lgap.setAttribute('opacity', 1); e.ltxt.setAttribute('opacity', 1); e.lgap.setAttribute('d', 'M355 352 H440'); e.ltxt.setAttribute('x', 397); e.ltxt.textContent = 'base out'; setTimeout(done, 800); }); },
      (e, done) => { e.lman.setAttribute('opacity', 1); tween(0.06, 0.8, 2400, (f) => { const d = e.ladder; e.lman.setAttribute('cx', 355 + (d.top.x - 355) * f - 22); e.lman.setAttribute('cy', 330 - d.h * f - 10); }, () => setTimeout(done, 400)); },
      (e, done) => { e.lmsg.textContent = 'Keep 3 points of contact: two feet and one hand'; e.lmsg.style.fill = '#24113D'; tween(0, 1, 1800, (k) => { e.lman.setAttribute('r', 12 + Math.sin(k * 12) * 1.5); }, () => setTimeout(done, 400)); }]
  };
  scenes.clamp = {
    svg: `<rect x="130" y="290" width="260" height="30" fill="#aab1c2" stroke="${S}" stroke-width="3"/><rect x="170" y="238" width="180" height="52" rx="4" fill="${WOOD}" stroke="${S}" stroke-width="3"/><path d="M180 262 H340" stroke="#b9854a" stroke-width="3"/>
      <rect id="scrap" x="230" y="226" width="60" height="12" rx="2" fill="#f0d29a" stroke="${S}" stroke-width="3" opacity="0"/>
      <path d="M200 70 H340 V110 H250 V320 H200 Z" fill="none"/><path d="M215 60 H345 V100 H280 V292 H215 Z" fill="#c9ced8" stroke="${S}" stroke-width="3" transform="translate(-30 0)"/>
      <g id="cscrew"><rect x="226" y="80" width="14" height="110" fill="#9aa3b5" stroke="${S}" stroke-width="2.5"/><rect id="cpad" x="208" y="190" width="50" height="14" rx="5" fill="#b7bcc8" stroke="${S}" stroke-width="3"/><g id="chandle" style="transform-origin:233px 78px"><rect x="170" y="70" width="126" height="14" rx="7" fill="#2b2b33" stroke="${S}" stroke-width="2.5"/></g></g>
      ${label(260, 385, 'Tighten gradually by hand')}`,
    steps: [
      (e, done) => { e.scrap.setAttribute('opacity', 1); e.scrap.animate([{ transform: 'translateY(-40px)', opacity: 0 }, { transform: 'translateY(0)', opacity: 1 }], { duration: 900, fill: 'forwards' }); setTimeout(done, 1400); },
      (e, done) => { e.cscrew.animate([{ transform: 'translateY(-30px)' }, { transform: 'translateY(0)' }], { duration: 900, fill: 'forwards' }); setTimeout(done, 1300); },
      (e, done) => { e.cscrew.animate([{ transform: 'translateY(0)' }, { transform: 'translateY(26px)' }], { duration: 1500, fill: 'forwards' }); e.chandle.animate([{ transform: 'rotate(0)' }, { transform: 'rotate(40deg)' }, { transform: 'rotate(-20deg)' }, { transform: 'rotate(20deg)' }, { transform: 'rotate(0)' }], { duration: 1500 }); setTimeout(done, 1900); },
      (e, done) => { e.chandle.animate([{ transform: 'rotate(0)' }, { transform: 'rotate(-25deg)' }, { transform: 'rotate(0)' }], { duration: 1200 }); setTimeout(done, 1600); }]
  };

  kinds.action = (p, v, api) => {
    const sc = stage(p); sc.classList.add('exploring'); v.append(sc); const def = scenes[p.action], N = p.steps.length; let cur = -1, busy = false, finished = false, token = 0;
    const area = el('div', 'xarea'), wrap = el('div', 'xwrap'); sc.append(area); area.append(wrap);
    const media = el('div', 'xhtml', `<svg viewBox="0 0 520 400" class="dgsvg"><rect x="4" y="4" width="512" height="392" rx="12" fill="#fffaf0" stroke="${S}" stroke-width="3"/>${def.svg}</svg>`); wrap.append(media);
    const els = {}; media.querySelectorAll('[id]').forEach((n) => { els[n.id] = n; }); def.init && def.init(els);
    const panel = el('div', 'xpanel', `<h2>${esc(p.title)}</h2><p class="xhint">${esc(p.hint || 'Watch each step, then press Next step.')}</p><div class="xcall"><h3><span class="xbadge">0</span>Ready</h3><div class="xtext">Press Next step to begin.</div></div><div class="actbar"><button class="abtn go">Next step ▶</button><button class="abtn re">↻ Replay</button></div><div class="xchips"></div>`); sc.append(panel);
    const call = panel.querySelector('.xcall'), chips = panel.querySelector('.xchips'), go = panel.querySelector('.go'), re = panel.querySelector('.re');
    p.steps.forEach((s, k) => chips.append(el('span', 'xchip', String(k + 1))));
    const reset = () => { token++; media.querySelector('svg').innerHTML = `<rect x="4" y="4" width="512" height="392" rx="12" fill="#fffaf0" stroke="${S}" stroke-width="3"/>${def.svg}`; media.querySelectorAll('[id]').forEach((n) => { els[n.id] = n; }); def.init && def.init(els); cur = -1; busy = false; [...chips.children].forEach((c) => c.classList.remove('on', 'done')); go.disabled = false; go.textContent = 'Next step ▶'; call.innerHTML = '<h3><span class="xbadge">0</span>Ready</h3><div class="xtext">Press Next step to begin.</div>'; narr.stop(); };
    const step = () => { if (busy || cur + 1 >= N) return; busy = true; go.disabled = true; cur++; const my = token, k = cur, txt = p.steps[k]; sfx.play('click');
      [...chips.children].forEach((c, j) => { c.classList.toggle('on', j === k); c.classList.toggle('done', j < k); });
      call.innerHTML = `<h3><span class="xbadge">${k + 1}</span>Step ${k + 1} of ${N}</h3><div class="xtext">${txt}</div>`; quickType(call.querySelector('.xtext'), 2.2); narr.speak(call.querySelector('.xtext').textContent, null);
      def.steps[Math.min(k, def.steps.length - 1)](els, () => { if (my !== token) return; busy = false; go.disabled = false; chips.children[k].classList.add('done'); if (k + 1 >= N) { go.textContent = 'All steps done ✓'; go.disabled = true; if (!finished) { finished = true; api.record(true); sfx.play('cheer'); api.unlock(); } } }); };
    go.onclick = step; re.onclick = reset;
    return { gate: true };
  };
  window.__action = { step: () => document.querySelector('.abtn.go').click(), done: () => /done/.test(document.querySelector('.abtn.go').textContent) };
})();
