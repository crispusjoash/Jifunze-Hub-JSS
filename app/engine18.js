// engine18.js: REVISION NOTES page (exercise-book sheet). Full, readable notes written to the KICD outcome, with definitions, tables, steps, exam tips and
// exam-style questions whose model answers reveal on click. Scrolls; can be printed. Does not gate the lesson (the learner reads at their own pace).
//  { type:'revnotes', title, outcome, sections:[ {t:'def', h, p} | {t:'list', h, items:[..]} | {t:'steps', h, items:[..]} | {t:'table', h, cols:[..], rows:[[..]]} | {t:'tip', h, p} | {t:'text', h, p} ], exam:[{q, a}] }
(function () {
  const rich = (s) => s;   // notes may use <b> and <i>
  const img = (k) => (window.__imgSrc ? window.__imgSrc(k) : '');
  // one block inside a question section
  const rvBlock = (b) => {
    switch (b.k) {
      case 'p': return `<p>${b.p}</p>`;
      case 'ul': return `<ul>${b.items.map((i) => `<li>${i}</li>`).join('')}</ul>`;
      case 'ol': return `<ol>${b.items.map((i) => `<li>${i}</li>`).join('')}</ol>`;
      case 'table': return `<table><thead><tr>${b.cols.map((c) => `<th>${c}</th>`).join('')}</tr></thead><tbody>${b.rows.map((r) => `<tr>${r.map((c) => `<td>${c}</td>`).join('')}</tr>`).join('')}</tbody></table>`;
      case 'wk': return `<div class="rv-wk"><div class="rv-wkh">${b.answerDelivery==='direct'?'Question and answer':b.isPractice ? 'Guided practice' : 'Worked example ' + b.n}</div><div class="rv-wkq">${b.q.map((l) => `<p>${l}</p>`).join('')}</div>${b.img ? `<figure class="rv-wkdia"><img src="${img(b.img)}" alt=""></figure>` : ''}${b.answerDelivery==='direct'?'':`<ol class="rv-wks">${b.steps.map((st) => `<li><div class="m">${st[0]}</div>${st[1] ? `<div class="w">${st[1]}</div>` : ''}</li>`).join('')}</ol>`}<div class="rv-wka"><b>${b.isPractice ? 'Reference points' : 'Answer'}</b>${b.a}</div></div>`;
      case 'box': return `<div class="rv-box"><b>${b.h || 'Remember'}</b> ${b.p}</div>`;
      case 'fig': return `<figure class="rv-fig${b.big ? ' big' : ''}"><div class="rv-figrow">${b.imgs.map((q) => `<div class="rv-fi">${q.img ? `<img src="${img(q.img)}" alt="${q.cap || ''}">` : ''}<b>${q.cap || ''}</b>${q.d ? `<span>${q.d}</span>` : ''}</div>`).join('')}</div>${b.cap ? `<figcaption>${b.cap}</figcaption>` : ''}</figure>`;
      case 'lab': b=window.ictlParts?.labelled(b)||b;return `<figure class="rv-fig rv-lab"><div class="rv-labpic"><div class="rv-labbox" style="width:${b.w || 300}px"><img src="${img(b.img)}" alt="${b.cap || ''}">${b.labels.map((l, i) => `<span class="rv-n" style="left:${l.x * 100}%;top:${l.y * 100}%">${i + 1}</span>`).join('')}</div></div><ol class="rv-leg">${b.labels.map((l) => `<li><b>${l.t}</b>${l.d ? ': ' + l.d : ''}</li>`).join('')}</ol>${b.cap ? `<figcaption>${b.cap}</figcaption>` : ''}</figure>`;
      case 'dia': return `<figure class="rv-fig rv-dia">${window.revDia ? window.revDia(b.d) : ''}${b.cap ? `<figcaption>${b.cap}</figcaption>` : ''}</figure>`;
      default: return '';
    }
  };
  const rvQ = (s, i) => `<section class="rv-sec rv-qs${s.kiq ? ' kiq' : ''}" id="rvq${i}">${s.kiq ? '<div class="rv-kiq">KEY INQUIRY QUESTION</div>' : ''}<h3 class="rv-qh"><span class="n">${i + 1}</span><span class="t">${s.h}</span></h3>${s.b.map(rvBlock).join('')}</section>`;
  kinds.revnotes = (p, v, api) => {
    const sc = el('div', 'scene revscene'); v.append(sc); sc.append(el('div', 'rv-top', `<span class="rv-badge">REVISION NOTES</span><span class="rv-title">${p.title}</span><button class="rv-print" title="Print or save as PDF">🖨 Print</button>`));
    const sheet = el('div', 'revsheet'); sc.append(sheet);
    const body = [`<div class="rv-outcome"><b>Learning outcome.</b> ${p.outcome}</div>`];
    const qs = p.sections.filter((s) => s.t === 'q');
    if (qs.length) body.push(`<div class="rv-index"><b>Questions answered in this sheet</b><ol>${qs.map((s, i) => `<li><a href="#" data-q="${i}">${s.h}</a></li>`).join('')}</ol></div>`);
    let qn = 0;
    p.sections.forEach((s) => { let h = `<h3>${s.h || ''}</h3>`;
      if (s.t === 'q') body.push(rvQ(s, qn++));
      else if (s.t === 'def') body.push(`<div class="rv-sec rv-def">${h}<p>${rich(s.p)}</p></div>`);
      else if (s.t === 'tip') body.push(`<div class="rv-sec rv-tip"><b>${s.h || 'Exam tip'}</b><p>${rich(s.p)}</p></div>`);
      else if (s.t === 'list') body.push(`<div class="rv-sec">${h}<ul>${s.items.map((i) => `<li>${rich(i)}</li>`).join('')}</ul></div>`);
      else if (s.t === 'steps') body.push(`<div class="rv-sec">${h}<ol>${s.items.map((i) => `<li>${rich(i)}</li>`).join('')}</ol></div>`);
      else if (s.t === 'table') body.push(`<div class="rv-sec">${h}<table><thead><tr>${s.cols.map((c) => `<th>${c}</th>`).join('')}</tr></thead><tbody>${s.rows.map((r) => `<tr>${r.map((c) => `<td>${rich(c)}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`);
      else body.push(`<div class="rv-sec">${h}<p>${rich(s.p)}</p></div>`); });
    if (p.exam && p.exam.length) body.push(`<div class="rv-sec rv-exam"><h3>Exam-style questions</h3>${p.exam.map((q, i) => `<div class="rv-q"><div class="qt"><span>Q${i + 1}</span> ${q.q}</div><button class="rv-show">Show model answer</button><div class="qa">${q.a}</div></div>`).join('')}</div>`);
    sheet.innerHTML = body.join('');const labelled=(p.sections||[]).flatMap(section=>section.b||[]).filter(block=>block.k==='lab');sheet.querySelectorAll('.rv-lab').forEach((figure,index)=>window.ictlParts?.decorateRevision(figure,labelled[index])); sheet.querySelectorAll('.rv-index a').forEach((a) => { a.onclick = (e) => { e.preventDefault(); const t = sheet.querySelector(`#rvq${a.dataset.q}`); if (t) sheet.scrollTo({ top: t.offsetTop - 8, behavior: 'smooth' }); sfx.play('click'); }; }); sheet.querySelectorAll('.rv-show').forEach((b) => { b.onclick = () => { const a = b.nextElementSibling; const open = a.classList.toggle('on'); b.textContent = open ? 'Hide answer' : 'Show model answer'; sfx.play('click'); }; });
    sc.querySelector('.rv-print').onclick = async () => {
      const closed = [...sheet.querySelectorAll('.qa:not(.on)')];
      const details = [...sheet.querySelectorAll('details:not([open])')];
      closed.forEach(a => a.classList.add('on')); details.forEach(a => a.open = true);
      // A repeated footer row reserves space on each printed page. A fixed
      // brand footer alone paints over the last lines, regardless of @page
      // margins. Move the existing nodes so diagrams/canvases remain intact.
      const printLayout=document.createElement('table');printLayout.className='rv-print-layout';
      const printBody=printLayout.createTBody().insertRow().insertCell();
      printBody.append(...sheet.childNodes);
      const printSpace=printLayout.createTFoot().insertRow().insertCell();
      printSpace.setAttribute('aria-hidden','true');printSpace.innerHTML='<div class="rv-print-space"></div>';
      sheet.append(printLayout);
      document.body.classList.add('printing-notes');
      const cleanup = () => { window.removeEventListener('afterprint', cleanup); document.body.classList.remove('printing-notes');if(printLayout.isConnected){while(printBody.firstChild)sheet.insertBefore(printBody.firstChild,printLayout);printLayout.remove();} closed.forEach(a => a.classList.remove('on')); details.forEach(a => a.open = false); };
      window.addEventListener('afterprint', cleanup, { once:true });
      if (document.fonts?.ready) await document.fonts.ready;
      await Promise.all([...sheet.querySelectorAll('img')].map(im => im.decode?.().catch(() => {})));
      await new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve)));
      try {
        if(window.Capacitor?.getPlatform?.()==='android' && window.Capacitor.nativePromise){
          await window.Capacitor.nativePromise('JssPrint','print',{}); cleanup();
        } else window.print();
      } catch (_) { cleanup(); alert('Printing could not start. Please try again.'); }
    };
    sc.append(el('div', 'rv-hint', 'Scroll to read all the notes. Click Next when you are ready.'));
    window.__rev = { sections: p.sections.length, exam: (p.exam || []).length };
    return {};
  };
})();
