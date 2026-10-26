// engine18.js: REVISION NOTES page (exercise-book sheet). Full, readable notes written to the KICD outcome, with definitions, tables, steps, exam tips and
// exam-style questions whose model answers reveal on click. Scrolls; can be printed. Does not gate the lesson (the learner reads at their own pace).
//  { type:'revnotes', title, outcome, sections:[ {t:'def', h, p} | {t:'list', h, items:[..]} | {t:'steps', h, items:[..]} | {t:'table', h, cols:[..], rows:[[..]]} | {t:'tip', h, p} | {t:'text', h, p} ], exam:[{q, a}] }
(function () {
  const rich = (s) => s;   // notes may use <b> and <i>
  kinds.revnotes = (p, v, api) => {
    const sc = el('div', 'scene revscene'); v.append(sc); sc.append(el('div', 'rv-top', `<span class="rv-badge">REVISION NOTES</span><span class="rv-title">${p.title}</span><button class="rv-print" title="Print or save as PDF">🖨 Print</button>`));
    const sheet = el('div', 'revsheet'); sc.append(sheet);
    const body = [`<div class="rv-outcome"><b>Learning outcome.</b> ${p.outcome}</div>`];
    p.sections.forEach((s) => { let h = `<h3>${s.h || ''}</h3>`;
      if (s.t === 'def') body.push(`<div class="rv-sec rv-def">${h}<p>${rich(s.p)}</p></div>`);
      else if (s.t === 'tip') body.push(`<div class="rv-sec rv-tip"><b>${s.h || 'Exam tip'}</b><p>${rich(s.p)}</p></div>`);
      else if (s.t === 'list') body.push(`<div class="rv-sec">${h}<ul>${s.items.map((i) => `<li>${rich(i)}</li>`).join('')}</ul></div>`);
      else if (s.t === 'steps') body.push(`<div class="rv-sec">${h}<ol>${s.items.map((i) => `<li>${rich(i)}</li>`).join('')}</ol></div>`);
      else if (s.t === 'table') body.push(`<div class="rv-sec">${h}<table><thead><tr>${s.cols.map((c) => `<th>${c}</th>`).join('')}</tr></thead><tbody>${s.rows.map((r) => `<tr>${r.map((c) => `<td>${rich(c)}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`);
      else body.push(`<div class="rv-sec">${h}<p>${rich(s.p)}</p></div>`); });
    if (p.exam && p.exam.length) body.push(`<div class="rv-sec rv-exam"><h3>Exam-style questions</h3>${p.exam.map((q, i) => `<div class="rv-q"><div class="qt"><span>Q${i + 1}</span> ${q.q}</div><button class="rv-show">Show model answer</button><div class="qa">${q.a}</div></div>`).join('')}</div>`);
    sheet.innerHTML = body.join(''); sheet.querySelectorAll('.rv-show').forEach((b) => { b.onclick = () => { const a = b.nextElementSibling; const open = a.classList.toggle('on'); b.textContent = open ? 'Hide answer' : 'Show model answer'; sfx.play('click'); }; });
    sc.querySelector('.rv-print').onclick = () => { sheet.querySelectorAll('.qa').forEach((a) => a.classList.add('on')); document.body.classList.add('printing-notes'); try { window.print(); } catch (_) {} setTimeout(() => document.body.classList.remove('printing-notes'), 800); };
    sc.append(el('div', 'rv-hint', 'Scroll to read all the notes. Click Next when you are ready.'));
    window.__rev = { sections: p.sections.length, exam: (p.exam || []).length };
    return {};
  };
})();
