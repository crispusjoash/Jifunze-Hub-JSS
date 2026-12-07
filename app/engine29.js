// engine29.js: MATHS helpers.
//   window.mhtml(str)  text with x^2, x_1 and \f{a|b} fractions -> HTML (used by the solve page and the maths notes)
//   kinds.solve        "Try it": worked problems with a typed answer, a hint, and a worked solution that is written out after every answer
//     { type:'solve', title, intro?, problems:[ { q:'Work out: (−3) + 7', a:['4'], unit?:'°C', hint:'Start at −3 and move 7 steps right.', work:['−3 + 7','= 4'] } ] }
(function () {
  const esc2 = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
  window.mhtml = (str) => { let s = esc2(str);
    s = s.replace(/\\f\{([^|}]*)\|([^}]*)\}/g, '<span class="mfr"><i>$1</i><b>$2</b></span>');
    s = s.replace(/\^\{([^}]*)\}/g, '<sup>$1</sup>').replace(/\^(-?\w)/g, '<sup>$1</sup>').replace(/_\{([^}]*)\}/g, '<sub>$1</sub>').replace(/_(\w)/g, '<sub>$1</sub>');
    return s; };
  const norm = (s) => String(s).toLowerCase().replace(/[−–—]/g, '-').replace(/\s+/g, '').replace(/(\d),(\d{3})/g, '$1$2').replace(/×/g, '*').replace(/÷/g, '/').replace(/,/g, '.');
  const num = (s) => { const t = norm(s).replace(/[a-z%°]+$/g, ''); let m; if ((m = /^(-?\d+(?:\.\d+)?)\/(-?\d+(?:\.\d+)?)$/.exec(t)) && +m[2]) return +m[1] / +m[2]; return /^-?\d*\.?\d+$/.test(t) ? parseFloat(t) : NaN; };
  const same = (given, want) => { const g = norm(given), w = norm(want); if (g === w) return true; const a = num(given), b = num(want); return !isNaN(a) && !isNaN(b) && Math.abs(a - b) < 1e-6; };

  kinds.solve = (p, v, api) => {
    const sc = el('div', 'scene sv2'); v.append(sc); const P = p.problems, N = P.length; let k = 0, solved = new Set(), wrong = 0, firstTry = true, done = false;
    sc.innerHTML = `<div class="sv-top"><span class="sv-badge">TRY IT</span><span class="sv-title">${esc(p.title)}</span><span class="sv-dots"></span></div><div class="sv-card"><div class="sv-n"></div><div class="sv-q"></div><div class="sv-row"><input class="sv-in" type="text" autocomplete="off" spellcheck="false" placeholder="Type your answer"><span class="sv-unit"></span><button class="sv-ck">Check</button><button class="sv-hint">Hint</button></div><div class="sv-fb"></div><div class="sv-work"></div><button class="sv-next">Next problem</button></div>${p.intro ? `<div class="sv-intro">${p.intro}</div>` : ''}`;
    const q$ = (s) => sc.querySelector(s), inp = q$('.sv-in'), fb = q$('.sv-fb'), work = q$('.sv-work'), nxt = q$('.sv-next'), dots = q$('.sv-dots');
    const paintDots = () => { dots.innerHTML = P.map((_, i) => `<i class="${solved.has(i) ? 'ok' : i === k ? 'cur' : ''}"></i>`).join(''); };
    const show = () => { const pr = P[k]; wrong = 0; firstTry = true; q$('.sv-n').textContent = `Problem ${k + 1} of ${N}`; q$('.sv-q').innerHTML = window.mhtml(pr.q); q$('.sv-unit').textContent = pr.unit || ''; inp.value = ''; inp.disabled = false; inp.classList.remove('ok', 'bad'); fb.textContent = ''; fb.className = 'sv-fb'; work.innerHTML = ''; nxt.style.display = 'none'; q$('.sv-ck').disabled = false; paintDots(); strip(sc, 'Type the answer, then click Check.'); if (!window.ictlFast) inp.focus(); };
    const reveal = (good) => { inp.disabled = true; q$('.sv-ck').disabled = true; const pr = P[k]; const ans = pr.a && pr.a[0] != null ? window.mhtml(pr.a[0]) + (pr.unit ? ' ' + esc(pr.unit) : '') : '';
      const lines = (pr.work || []).filter((l) => !ans || window.mhtml(l) !== window.mhtml(pr.a[0]));      // a working line that only repeats the answer is shown once, in the answer box
      const direct=window.ictlAnswerDelivery?.problem(pr)==='direct';
      work.innerHTML = (!direct&&lines.length ? '<b>Working</b><ol class="sv-steps">' + lines.map((l) => `<li>${window.mhtml(l)}</li>`).join('') + '</ol>' : '') + (ans ? `<div class="sv-final"><i>Answer</i><span>${ans}</span></div>` : '')+(direct&&lines.length?'<details><summary>Explanation</summary>'+lines.map(l=>'<p>'+window.mhtml(l)+'</p>').join('')+'</details>':'');
      if (k < N - 1) { nxt.style.display = ''; } else if (solved.size === N || !good) { /* last problem finished */ } };
    const finishAll = () => { if (done) return; done = true; sfx.play('cheer'); api.record(wrong === 0); api.unlock(); strip(sc, 'Well done! Click on Next to continue.', true); };
    const check = () => { if (inp.disabled) return; const val = inp.value.trim(); if (!val) return; const pr = P[k], ok = pr.a.some((a) => same(val, a)); window.__solve && (window.__solve.last = ok);
      if (ok) { sfx.play('cheer'); inp.classList.add('ok'); fb.className = 'sv-fb good'; fb.textContent = firstTry ? 'Correct! Well done.' : 'Correct. Now you have it.'; solved.add(k); paintDots(); reveal(true); if (solved.size === N) finishAll(); }
      else { sfx.play('bad'); wrong++; firstTry = false; inp.classList.add('bad'); setTimeout(() => inp.classList.remove('bad'), 500); fb.className = 'sv-fb bad'; fb.textContent = wrong === 1 ? 'Not quite. Try again, or click Hint.' : wrong === 2 ? 'Not yet. Read the hint, then try once more.' : 'Let us look at the worked solution together.'; if (wrong >= 3) { solved.add(k); paintDots(); reveal(false); if (solved.size === N) finishAll(); } } };
    q$('.sv-ck').onclick = check; inp.onkeydown = (e) => { if (e.key === 'Enter') check(); };
    q$('.sv-hint').onclick = () => { sfx.play('click'); fb.className = 'sv-fb hint'; fb.innerHTML = '<b>Hint:</b> ' + window.mhtml(P[k].hint || 'Work one step at a time.'); };
    nxt.onclick = () => { sfx.play('click'); if (k < N - 1) { k++; show(); } };
    window.__solve = { n: N, get k() { return k; }, get done() { return done; }, last: null, run() { const lp = () => { if (done) return; if (!inp.disabled) { inp.value = P[k].a[0]; check(); } else if (nxt.style.display !== 'none') nxt.click(); setTimeout(lp, 30); }; lp(); } };
    show(); return { gate: true };
  };
  const strip = (sc, t, ready) => { let b = sc.querySelector('.fsn-bar'); if (!b) { b = el('div', 'fsn-bar'); sc.append(b); } b.innerHTML = `<span>${t}</span>`; b.classList.toggle('ready', !!ready); };
})();
