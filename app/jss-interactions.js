// Silent learning activities built from the topic's existing questions and working.
(function () {
  const node = (tag, cls, text) => { const n = document.createElement(tag); n.className = cls || ''; if (text !== undefined) n.textContent = text; return n; };
  const button = (text, action, cls = '') => { const b = node('button', cls, text); b.type = 'button'; b.onclick = action; return b; };
  const plain = html => { const n = node('div'); n.innerHTML = html || ''; return n.textContent; };
  function questions(page) {
    const topic = window.ictlJssNotes.context(page).topic;
    const authored = page.ptWalkthrough?.checks || [];
    const list = [...authored, ...(topic?.items || []).flatMap(item => item.questions || [])];
    const terms = new Set(plain(page.title + ' ' + (page.steps || []).map(s => s.t).join(' ')).toLowerCase().match(/[\p{L}\p{N}]{3,}/gu) || []);
    return list.filter(q => typeof q.q === 'string' && q.q.trim() && (q.type === 'tf' ? typeof q.answer === 'boolean' : Array.isArray(q.options) && q.options.every(o => typeof o.text === 'string') && q.options.filter(o => o.correct).length === 1 && q.options.some(o => !o.correct)))
      .map((q, index) => ({ q, index, score: (authored.includes(q) && !page.work ? 1000 : 0) + (plain(q.q).toLowerCase().match(/[\p{L}\p{N}]{3,}/gu) || []).filter(t => terms.has(t)).length }))
      .sort((a, b) => b.score - a.score || a.index - b.index).map(item => item.q);
  }
  function install({ root, page, picture, controls, stop, getBeat }) {
    let panel = null, activeTab = 'check', questionIndex = 0, step = 0;
    const deck = questions(page);
    const trigger = button('Try it', () => open(), 'sn-practice');
    trigger.setAttribute('aria-expanded', 'false'); controls.insertBefore(trigger, controls.querySelector('.sn-status'));
    const close = () => { panel?.remove(); panel = null; trigger.setAttribute('aria-expanded', 'false'); trigger.focus(); };
    function open() {
      stop(); close();
      panel = node('section', 'sn-interactive'); panel.setAttribute('aria-label', 'Explore and practise');
      const head = node('div', 'sn-interactive-head'); head.append(node('strong', '', 'Explore & practise'), button('Back to lesson', close)); panel.append(head);
      const tabs = node('nav', 'sn-practice-tabs'); tabs.setAttribute('aria-label', 'Learning activities');
      const modes = [['check', 'Quick check'], ...(page.work ? [['working', window.ictlAnswerDelivery?.mode(page)==='direct'?'Answer':'Build the solution']] : []), ...(getBeat()?.visual?.kind === 'gallery' ? [['image', 'Inspect the image']] : [])];
      if (!modes.some(([id]) => id === activeTab)) activeTab = 'check';
      const body = node('div', 'sn-practice-body');
      for (const [id, label] of modes) {
        const tab = button(label, () => { activeTab = id; open(); }); tab.setAttribute('aria-pressed', String(activeTab === id)); tabs.append(tab);
      }
      panel.append(tabs, body); picture.append(panel); trigger.setAttribute('aria-expanded', 'true');
      if (activeTab === 'working') working(body); else if (activeTab === 'image') image(body); else quiz(body);
      panel.addEventListener('keydown', event => { if (event.key === 'Escape') { event.stopPropagation(); close(); } });
      requestAnimationFrame(() => head.querySelector('button').focus());
    }
    function quiz(body) {
      if (!deck.length) {
        body.append(node('p', '', 'Explain this idea in your own words, then compare it with the lesson.'));
        const answer = node('div', 'sn-practice-explanation'); answer.hidden = true; answer.textContent = getBeat()?.caption || '';
        const reveal = button('Compare with the explanation', () => { answer.hidden = false; reveal.disabled = true; });
        body.append(reveal, answer); return;
      }
      const q = deck[questionIndex % deck.length];
      body.append(node('small', '', `Topic check ${questionIndex % deck.length + 1} of ${deck.length}`));
      const prompt = node('h4'); prompt.dir = 'auto'; prompt.innerHTML = q.q; body.append(prompt); window.ictlTypeset?.(prompt);
      let options = q.type === 'tf' ? [{ text: 'True', correct: q.answer }, { text: 'False', correct: !q.answer }] : q.options.map(o => ({ ...o }));
      for (let i = options.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [options[i], options[j]] = [options[j], options[i]]; }
      const choices = node('div', 'sn-practice-choices'), feedback = node('p', 'sn-practice-feedback'); feedback.setAttribute('role', 'status');
      let solved = false;
      for (const option of options) {
        const choice = button('', () => {
          if (solved) return;
          if (option.correct) {
            solved = true; choice.classList.add('correct'); feedback.textContent = 'Correct. ' + plain(q.why || q.explain || '');
            for (const b of choices.children) b.disabled = true;
            next.hidden = false;
          } else { choice.classList.add('incorrect'); choice.setAttribute('aria-pressed', 'true'); feedback.textContent = 'Not quite. Think it through and try again.'; }
        }); choice.dir = 'auto'; choice.innerHTML = option.text; window.ictlTypeset?.(choice); choices.append(choice);
      }
      const next = button('Another question', () => { questionIndex++; open(); }); next.hidden = true;
      body.append(choices, feedback, next);
    }
    function working(body) {
      if(window.ictlAnswerDelivery?.mode(page)==='direct'){
        body.append(node('p','','Think of your answer, then compare it with the reference.'));
        const question=node('div','sn-practice-question');question.textContent=ictlAnswerDelivery.question(page);body.append(question);
        const reveal=button('Show answer',()=>{const answer=node('div','sn-practice-explanation');answer.innerHTML=ictlAnswerDelivery.answer(page);body.append(answer);const more=ictlAnswerDelivery.details(page);if(more){const details=node('details'),summary=node('summary','','Explanation'),copy=node('div','sn-practice-explanation');copy.innerHTML=more;details.append(summary,copy);body.append(details);}reveal.remove();window.ictlTypeset?.(body);});body.append(reveal);return;
      }
      body.append(node('p', '', 'Work out each step yourself, then reveal it to compare.'));
      const question = node('div', 'sn-practice-question'); question.dir = 'auto'; question.innerHTML = (page.steps?.[0]?.t || '').split('<p class="wk-go">')[0]; body.append(question);
      const list = node('ol', 'sn-practice-working');
      for (const item of page.work.steps.slice(0, step)) { const li = node('li'); li.innerHTML = item.line + (item.why ? `<p>${item.why}</p>` : ''); list.append(li); }
      body.append(list);
      if (step < page.work.steps.length) body.append(button('Reveal step ' + (step + 1), () => { step++; open(); }));
      else {
        const answer = node('div', 'sn-practice-explanation'); answer.innerHTML = page.work.answer; body.append(answer, button('Try the solution again', () => { step = 0; open(); }));
      }
      window.ictlTypeset?.(body);
    }
    function image(body) {
      const items = getBeat()?.visual?.items || [];
      for (const item of items) {
        const figure = node('figure', 'sn-inspect-figure'), img = node('img'); img.src = window.__imgSrc(item.img); img.alt = item.label || 'Lesson illustration';
        const drawing = node('div', 'sn-inspect-drawing'); drawing.append(img); figure.append(drawing);
        if (item.label) figure.append(node('figcaption', '', item.label));
        if (item.ring) {
          const spot = button(item.ring.tag || '?', () => {
            detail.hidden = !detail.hidden; spot.setAttribute('aria-expanded', String(!detail.hidden));
          }); spot.className = 'sn-inspect-spot'; spot.style.left = (item.ring.x * 100) + '%'; spot.style.top = (item.ring.y * 100) + '%'; spot.setAttribute('aria-label', 'Explore highlighted detail'); spot.setAttribute('aria-expanded', 'false');
          const detail = node('p', 'sn-practice-explanation', getBeat()?.caption || ''); detail.hidden = true;
          drawing.append(spot); figure.append(detail);
        }
        body.append(figure);
      }
    }
    return { close: () => { panel?.remove(); panel = null; trigger.setAttribute('aria-expanded', 'false'); }, dispose: () => { panel?.remove(); trigger.remove(); } };
  }
  window.ictlJssInteractions = { install, questions };
})();
