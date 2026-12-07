// Adapt existing Grade 8 notes without rewriting the curriculum or its exercises.
(function () {
  const evidence = window.ictlGrade8Visuals;
  const contexts = new WeakMap(), stories = new WeakMap();
  const plain = html => { const node = document.createElement('div'); node.innerHTML = html || ''; return node.textContent.replace(/\s+/g, ' ').trim(); };
  const escapeRx = value => value.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  const isGrade8 = () => /\/grade8\//.test(window.ictl?.ctx?.subject?.base || '');
  const normalize = value => plain(Array.isArray(value) ? value.join(' ') : value).replace(/\s+/g, '').toLowerCase();
  function fingerprint(value) {
    let hash = 2166136261;
    for (let i = 0; i < value.length; i++) hash = Math.imul(hash ^ value.charCodeAt(i), 16777619);
    return (hash >>> 0).toString(16).padStart(8, '0');
  }
  function context(page) {
    const mod = window.ictl?.ctx?.mod, subject = window.ictl?.ctx?.subject;
    const cached = contexts.get(page); if (cached?.mod === mod) return cached;
    const folder = subject?.base?.match(/grade8\/([^/]+)/)?.[1] || '';
    const topic = mod?.topics?.find(t => t.items.some(item => item.pages?.includes(page)));
    const mid = mod?.id?.match(/\d+-\d+$/)?.[0] || '';
    const signature = [folder, mod?.id || '', page.title || '', page.work?.diagram || '', (page.steps || []).map(s => s.t).join('\x1e')].join('|');
    const result = { folder, mod, topic, key: fingerprint(signature), deny: evidence?.deny?.[`g8:${folder}:${mid}:${topic?.id}`] || [] };
    contexts.set(page, result); return result;
  }
  function matches(ref, text, heading = '') {
    const info = evidence?.assets?.[ref];
    if (!info || info.exists === false) return false;
    const value = plain(text).toLocaleLowerCase();
    const haystack = info.skill ? value + ' ' + heading.toLocaleLowerCase() : value;
    if (info.pattern) {
      try { return new RegExp(info.pattern, 'iu').test(haystack); } catch (_) { /* Nonportable legacy patterns use their explicit terms. */ }
    }
    return (info.terms || []).some(term => new RegExp('(?<![\\p{L}\\p{N}])' + escapeRx(term) + '(?:s|es|ed|ing)?(?![\\p{L}\\p{N}])', 'iu').test(haystack));
  }
  function allowed(ref, text, ctx, options = {}) {
    if (!ref || ref.startsWith('char:') || ctx.deny.includes(ref) || ctx.deny.includes(ref.replace(/^x_/, ''))) return false;
    if (evidence?.assets?.[ref]?.exists === false) return false;
    if (options.trusted?.includes(ref)) return true;
    if (ref.startsWith('g8c_')) return false; // Numeric labels require the example's own measurements.
    if (options.explicit && /^(?:fb8_|g8m_|tools_|ld_.*_s\d|x_d_)/.test(ref)) return true;
    return matches(ref, text, options.heading || '');
  }
  function chunks(html) {
    const source = document.createElement('div'); source.innerHTML = html || '';
    const heading = source.querySelector('h3,h4'); const title = heading?.textContent || '';
    if (heading) heading.remove();
    // Block separators preserve word boundaries when ranges cross nested lists.
    source.querySelectorAll('li,p,div,tr,td,th,ul,ol').forEach(node => { node.prepend(document.createTextNode(' ')); node.append(document.createTextNode(' ')); });
    const walker = document.createTreeWalker(source, NodeFilter.SHOW_TEXT), nodes = [];
    let size = 0; while (walker.nextNode()) { const node = walker.currentNode; nodes.push({ node, start: size, end: size + node.length }); size += node.length; }
    const rowStarts = [...new Set([...source.querySelectorAll('li,tr')].map(row => nodes.find(n => row.contains(n.node) && n.node.textContent.trim())?.start).filter(value => value !== undefined))].sort((a, b) => a - b);
    const text = source.textContent; if (!text.trim()) return title ? [{ title, html: '', caption: title }] : [];
    const point = offset => { const entry = nodes.find(n => n.end > offset) || nodes.at(-1); return [entry.node, Math.max(0, Math.min(entry.node.length, offset - entry.start))]; };
    const result = []; let start = 0;
    while (start < size) {
      let end = Math.min(size, start + 180);
      if (end < size) {
        const segment = text.slice(start, end), sentences = [...segment.matchAll(/[.!?。！？;]\s+/gu)];
        const sentence = sentences.filter(m => m.index >= 70).at(-1);
        const space = segment.lastIndexOf(' ');
        const following = [...text.slice(start, Math.min(size, start + 300)).matchAll(/[.!?。！？;](?:\s+|$)/gu)].find(m => m.index >= 180);
        end = sentence ? start + sentence.index + sentence[0].length : following ? start + following.index + following[0].length : space >= 70 ? start + space : end;
        if (text.charCodeAt(end) >= 0xdc00 && text.charCodeAt(end) <= 0xdfff) end--;
      }
      const rows = rowStarts.filter(offset => offset >= start && offset < end);
      // Keep one instruction per scene so another bullet cannot approve an unrelated image.
      const boundary = rows.find(offset => offset > start + 20);
      if (rows.length > 1 && boundary !== undefined) end = boundary;
      const range = document.createRange(), [a, ai] = point(start), [b, bi] = point(end);
      range.setStart(a, ai); range.setEnd(b, bi);
      const fragment = document.createElement('div'); fragment.append(range.cloneContents());
      [...fragment.querySelectorAll('li,p,div,ul,ol,tr')].reverse().forEach(node => {
        if (!node.textContent.trim() && !node.querySelector('img,svg')) node.remove();
      });
      [...fragment.querySelectorAll('li')].reverse().forEach(node => {
        const children = [...node.childNodes].filter(n => n.nodeType !== 3 || n.textContent.trim());
        if (children.length && children.every(n => ['UL', 'OL'].includes(n.tagName))) node.replaceWith(...children.flatMap(n => [...n.children]));
      });
      const caption = fragment.textContent.replace(/\s+/g, ' ').trim();
      if (caption) result.push({ title, html: fragment.innerHTML, caption });
      start = end;
    }
    return result;
  }
  function gallery(page, step, chunk, ctx, rule) {
    let pictures = (page.pics || []).map((p, i) => ({ ...p, originalIndex: i }));
    if (step.pic) { const target = pictures.find(p => !p.img.startsWith('char:')); if (target) target.img = step.pic; else pictures.push({ img: step.pic, originalIndex: 0 }); }
    if (step.on) pictures = pictures.filter(p => step.on.includes(p.originalIndex));
    if (step.ring) pictures = pictures.filter(p => p.originalIndex === step.ring.i);
    pictures = pictures.filter(p => allowed(p.img, chunk.caption, ctx, { trusted: rule?.trusted, explicit: !!step.pic, heading: chunk.title + ' ' + page.title }));
    if (!pictures.length) return { kind: 'none' };
    return { kind: 'gallery', items: pictures.slice(0, 4).map(p => ({ img: p.img, label: p.label || evidence?.assets?.[p.img]?.label || '', ring: step.ring && p.originalIndex === step.ring.i ? { ...step.ring, tag: step.tag } : null })) };
  }
  function make(page) {
    if (page.story?.beats?.length) return page.story;
    if (stories.has(page)) return stories.get(page);
    const ctx = context(page), rule = evidence?.pages?.[ctx.key], beats = [];
    if (page.work) {
      const work = page.work, question = (page.steps?.[0]?.t || '').split('<p class="wk-go">')[0];
      const diagram = rule && 'work' in rule ? rule.work : null;
      const visual = (index, answer) => ({ kind: 'working', title: work.title || page.title, diagram,
        lines: work.steps.slice(0, index).map(s => s.line), answer: answer ? work.answer : '', answerLabel: work.alabel || 'Answer' });
      for (const part of chunks(question.replace(/<i>Question<\/i>/, ''))) beats.push({ ...part, title: part.title || 'Question', label: 'Read the question', visual: visual(0, false) });
      work.steps.forEach((step, i) => {
        for (const part of chunks(`<p>${step.line}</p>${step.why ? `<p>${step.why}</p>` : ''}`)) beats.push({ ...part, title: 'Step ' + (i + 1), label: work.title || 'Worked example', visual: visual(i + 1, false) });
      });
      for (const part of chunks(work.answer)) beats.push({ ...part, title: work.alabel || 'Answer', label: work.title || 'Worked example', visual: visual(work.steps.length, true) });
    } else {
      (page.steps || []).forEach(step => {
        for (const part of chunks(step.t)) beats.push({ ...part, title: part.title || page.title, label: 'Notes', visual: gallery(page, step, part, ctx, rule) });
      });
    }
    const story = { beats }; stories.set(page, story); return story;
  }
  function workImage(block, ctx) {
    const key = ctx.folder + '|' + (ctx.mod?.id || '') + '|' + normalize(block.q || '');
    return Object.hasOwn(evidence?.workByQuestion || {}, key) ? { known: true, image: evidence.workByQuestion[key] } : { known: false, image: null };
  }
  function filterBoard(page) {
    const ctx = context(page); let change = false, currentWork = null, preceding = page.title;
    const prefix = ctx.folder + '|' + (ctx.mod?.id || '') + '|';
    const questions = Object.entries(evidence?.workByQuestion || {}).filter(([key]) => key.startsWith(prefix)).map(([key, image]) => [key.slice(prefix.length), image]);
    const beats = page.beats.map(beat => {
      const images = beat.ops.filter(op => op.o === 'im');
      const imageLabel = (op, image) => op.o === 'w' && (evidence?.assets?.[image.src]?.labels || [evidence?.assets?.[image.src]?.label]).some(label => label && normalize(label) === normalize(op.t));
      const pictureOnly = beat.photo && /^(?:Look at (?:this picture|the picture|these pictures)|Pictures for this part|Tazama picha|Picha za sehemu hii)/.test(beat.say || '');
      const text = pictureOnly ? preceding : (beat.full || beat.say || '') + ' ' + beat.ops.filter(op => op.o === 'w' && !op.blend && !images.some(image => imageLabel(op, image))).map(op => op.t).join(' ');
      if (!pictureOnly) preceding = text;
      const question = questions.find(([q]) => q.length > 15 && normalize(text).includes(q));
      if (question) currentWork = question;
      else if (/worked example \d|mfano \d/i.test(beat.say || '')) currentWork = null;
      let ops = beat.ops.map(op => {
        if (op.o === 'im' && op.src.startsWith('g8c_') && currentWork?.[1] && op.src !== currentWork[1]) { change = true; return { ...op, src: currentWork[1] }; }
        return op;
      });
      const removed = ops.filter(op => op.o === 'im' && !allowed(op.src, text, ctx, { explicit: !op.blend, trusted: currentWork?.[1] ? [currentWork[1]] : [] }));
      if (!removed.length) return ops.some((op, i) => op !== beat.ops[i]) ? { ...beat, ops } : beat;
      change = true;
      ops = ops.filter(op => !removed.includes(op) && !(op.blend && removed.some(r => r.blend)) && !removed.some(image => imageLabel(op, image) && op.y >= image.y + image.h - 12 && op.y <= image.y + image.h + 90));
      if (beat.photo && !ops.some(op => op.o === 'im') && /^(?:Look at (?:this picture|the picture|these pictures)|Pictures for this part|Tazama picha|Picha za sehemu hii)/.test(beat.say || '')) return null;
      return { ...beat, ops };
    }).filter(Boolean);
    return change ? { ...page, beats } : page;
  }
  function filterRevision(page) {
    const ctx = context(page), result = structuredClone(page);
    function section(section) {
      if (!Array.isArray(section.b)) return;
      let preceding = section.title || '';
      section.b = section.b.filter(block => {
        const body = JSON.stringify(Object.fromEntries(Object.entries(block).filter(([k]) => !['img','imgs','cap'].includes(k))));
        const text = block.k === 'fig' ? preceding : plain(body);
        if (typeof block.img === 'string') {
          const example = workImage(block, ctx);
          const replacement = example.known ? example.image : allowed(block.img, text, ctx, { explicit: true }) ? block.img : null;
          if (replacement) block.img = replacement; else delete block.img;
        }
        if (Array.isArray(block.imgs)) {
          block.imgs = block.imgs.filter(image => allowed(image.img, text, ctx, { explicit: true }));
          if (block.k === 'fig' && !block.imgs.length) return false;
        }
        if (block.k !== 'fig') preceding = text;
        return true;
      });
    }
    (result.sections || []).forEach(section);
    return result;
  }
  window.ictlGrade8Notes = { isGrade8, make, context, allowed, filterBoard, filterRevision, chunks };
  for (const [type, filter] of [['board', filterBoard], ['revnotes', filterRevision]]) {
    const original = kinds[type];
    if (original) kinds[type] = (page, view, api) => original(isGrade8() ? filter(page) : page, view, api);
  }
})();
