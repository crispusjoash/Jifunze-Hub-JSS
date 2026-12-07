// Adapt existing JSS notes without rewriting the curriculum or its exercises.
(function () {
  const evidence = window.ictlJssVisuals;
  const contexts = new WeakMap(), stories = new WeakMap(), questionIndexes = new Map();
  const plain = html => { if (!/[<&]/.test(html || '')) return String(html || '').replace(/\s+/g, ' ').trim(); const node = document.createElement('div'); node.innerHTML = html || ''; return node.textContent.replace(/\s+/g, ' ').trim(); };
  const escapeRx = value => value.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  const isJss = () => /\/grade[789]\//.test(window.ictl?.ctx?.subject?.base || '');
  const isGrade8 = () => /\/grade8\//.test(window.ictl?.ctx?.subject?.base || '');
  const normalize = value => plain(Array.isArray(value) ? value.join(' ') : value).replace(/\s+/g, '').toLowerCase();
  function fingerprint(value) {
    let hash = 2166136261;
    for (let i = 0; i < value.length; i++) hash = Math.imul(hash ^ value.charCodeAt(i), 16777619);
    return (hash >>> 0).toString(16).padStart(8, '0');
  }
  function context(page) {
    const mod = window.ictl?.ctx?.mod, subject = window.ictl?.ctx?.subject;
    const cached = contexts.get(page); if (cached?.mod === mod && cached?.subject === subject) return cached;
    const folder = subject?.base?.match(/grade[789]\/([^/]+)/)?.[1] || '';
    const topic = mod?.topics?.find(t => t.items.some(item => item.pages?.includes(page)));
    const mid = mod?.id?.match(/\d+-\d+$/)?.[0] || '';
    const grade = Number(subject?.base?.match(/grade([789])\//)?.[1]);
    const signature = [String(grade), folder, mod?.id || '', page.title || '', page.work?.diagram || '', (page.steps || []).map(s => s.t).join('\x1e')].join('|');
    const result = { grade, folder, subject, mod, topic, key: fingerprint(signature), deny: evidence?.deny?.[`g${grade}:${folder}:${mid}:${topic?.id}`] || [] };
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
    if(!ref||ctx.deny.includes(ref)||ctx.deny.includes(ref.replace(/^x_/,'')))return false;
    if(ref.startsWith('char:'))return !!options.authoredFigure&&ART.has(ref.split(':')[1]);
    if (evidence?.assets?.[ref]?.exists === false) return false;
    const requiredContext=evidence?.assets?.[ref]?.requiredContext;
    if(requiredContext&&!new RegExp(requiredContext,'iu').test([plain(text),ctx.mod?.title,ctx.topic?.title,options.heading].filter(Boolean).join(' ')))return false;
    if(options.authoredDrawing&&ref==='ld_water_cycle_bw'&&ctx.folder==='social-studies'&&/weather|climate/i.test(ctx.mod?.title||''))return true;
    if(options.authoredDrawing&&ref==='ld_bird_hen'&&ctx.folder==='agriculture-nutrition'&&/poultry/i.test(ctx.mod?.title||''))return true;
    if(options.authoredDrawing&&ref==='ld_balanced_diet'&&ctx.folder==='agriculture-nutrition'&&/balanced meal|cooking/i.test(ctx.mod?.title||''))return true;
    if(options.authoredDrawing&&ref==='ld_ear'&&ctx.folder==='integrated-science'&&/waves|sound/i.test(ctx.mod?.title||''))return true;
    if(options.authoredDrawing&&ref==='ld_human_body'&&/^creative-arts/.test(ctx.folder)&&/draw.*human figure/i.test(ctx.topic?.title||''))return true;
    const scoped = window.ictlWalkthroughDiagrams?.find(d => d.img === ref.replace(/_s\d+$/, ''));
    if (scoped?.topicPattern && /^(?:integrated-science|agriculture-nutrition)$/.test(ctx.folder || '')) {
      if (!new RegExp(scoped.topicPattern, 'iu').test([ctx.mod?.title,ctx.topic?.title].join(' '))) return false;
    }
    if (options.explicit && /^(icon|pic):/.test(ref) && window.__imgSrc?.(ref)) return true;
    if (options.trusted?.includes(ref)) return true;
    // A "copy this drawing" beat has little subject vocabulary of its own.
    // Validate an authored line drawing against its actual lesson as well.
    // Keep the subject and biological scope checks; image captions alone
    // must never approve a picture.
    if (options.authoredDrawing && scoped && (!scoped.subjects || scoped.subjects.includes(ctx.folder))) {
      const lesson = [ctx.mod?.title, ctx.topic?.title, options.heading].filter(Boolean).join(' ');
      const authoredLabel=evidence?.assets?.[ref]?.label;
      if(authoredLabel&&normalize(options.heading||'').includes(normalize(authoredLabel)))return true;
      if (new RegExp(scoped.pattern, 'iu').test(plain(text)+' '+lesson)) return true;
      if (matches(ref,plain(text)+' '+lesson)) return true;
    }
    if(options.authoredDrawing && /^ld_/.test(ref) && !scoped && matches(ref,[text,ctx.mod?.title,ctx.topic?.title,options.heading].join(' ')))return true;
    if (/^g[789]c_/.test(ref)) return false; // Numeric labels require the example's own measurements.
    if (options.explicit && /^(?:fb[789]_|g[789][mx]_|tools_|ld_.*_s\d|x_d_)/.test(ref)) return true;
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
        const following = [...text.slice(start, Math.min(size, start + 600)).matchAll(/[.!?。！？;](?:\s+|$)/gu)].find(m => m.index >= 180);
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
      const ancestor=range.commonAncestorContainer.nodeType===1?range.commonAncestorContainer:range.commonAncestorContainer.parentElement;
      for(let parent=ancestor;parent&&parent!==source;parent=parent.parentElement){const wrapper=parent.cloneNode(false);wrapper.append(...fragment.childNodes);fragment.append(wrapper);}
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
    pictures = pictures.filter(p => allowed(p.img, chunk.caption, ctx, { trusted: [...(rule?.trusted||[]),...(page.visualSupport||[]),...(page.reviewedPictures||[])], explicit: !!step.pic || /^(?:icon|pic):/.test(p.img), heading: chunk.title + ' ' + page.title }));
    if (!pictures.length) {
      if (/^(?:integrated-science|agriculture-nutrition)$/.test(ctx.folder) && /plant|crop|garden/i.test(ctx.mod?.title || '') && /lamina|midrib|petiole|leaf margin/i.test(chunk.caption)) return { kind: 'leaf' };
      if (ctx.grade === 9 && ctx.folder === 'pre-technical' && /1-[123]$/.test(ctx.mod?.id || '')) return { kind: 'none' };
      const cue = document.createElement('div'); cue.innerHTML = chunk.html || '';
      const content = [chunk.title || '', page.title || '', ...[...cue.querySelectorAll('b,strong,em')].map(n => n.textContent)].join(' ');
      const sw = ctx.folder === 'kiswahili';
      const candidates = (window.ictlWalkthroughDiagrams || []).filter(d => !ctx.deny.includes(d.img) && !ctx.deny.includes(d.img.replace(/^x_/, '')) && d.subjects.includes(ctx.folder) && (!d.topicPattern || new RegExp(d.topicPattern, 'iu').test(ctx.mod?.title || '')) && (() => {
        const pattern = sw ? d.swPattern : d.pattern;
        if (!pattern) return false;
        try { return new RegExp(pattern, 'iu').test(content); } catch (_) { return false; }
      })()).slice(0, 2);
      if (candidates.length) return { kind: 'gallery', items: candidates.map(d => ({ img: d.img, label: sw ? d.swLabel : d.label, stages: d.stages })) };
      return { kind: 'none' };
    }

    return { kind: 'gallery', items: pictures.slice(0, 4).map(p => ({ img: p.img, label: p.label || evidence?.assets?.[p.img]?.label || '', stages: window.ictlWalkthroughDiagrams?.find(d => d.img === p.img)?.stages, ring: step.ring && p.originalIndex === step.ring.i ? { ...step.ring, tag: step.tag } : null })) };
  }
  function concept(part) {
    const fragment = document.createElement('div'); fragment.innerHTML = part.html || '';
    const pairs = [...fragment.querySelectorAll('tr')].filter(row => !row.querySelector('th')).map(row => [...row.querySelectorAll('td')].map(cell => cell.textContent.trim())).filter(cells => cells.length === 2 && cells.every(v => v && v.length < 180));
    if (pairs.length) return { kind: 'pairs', items: pairs.slice(0, 4) };
    const terms = [...new Set([...fragment.querySelectorAll('strong,b,em')].map(n => n.textContent.trim()).filter(t => t.length >= 3 && t.length <= 90))];
    const lines = terms.length >= 2 ? terms.slice(0, 4) : part.caption.split(/(?<=[.!?;。！？])\s+/u).filter(Boolean);
    return { kind: 'concept', title: part.title || 'Key idea', items: lines.length ? lines : [part.caption] };
  }
  function make(page,{wholeSteps=false}={}) {
    const ctx = context(page);
    const reviewed = page.work && window.ictlReviewedWorkDiagrams?.find(entry=>entry.grade===ctx.grade&&entry.folder===ctx.folder&&entry.moduleId===ctx.mod?.id&&entry.topicId===ctx.topic?.id&&entry.title===page.title&&entry.diagram===page.work.diagram&&entry.answer===page.work.answer&&entry.steps===(page.steps||[]).map(step=>step.t||'').join('\x1e'));
    if (!reviewed&&page.story?.beats?.length&&(!page.work||window.ictlAnswerDelivery?.mode(page)!=='direct')) return page.story;
    if (!wholeSteps&&stories.has(page)) return stories.get(page);
    const rule = evidence?.pages?.[ctx.key], beats = [];
    if (page.work) {
      const work = page.work, question = (page.steps?.[0]?.t || '').split('<p class="wk-go">')[0];
      const diagram = rule && 'work' in rule ? rule.work : null;
      const visual = (index, answer) => reviewed?{kind:'gallery',items:[{img:reviewed.diagram,label:reviewed.caption}]}:({ kind: work.referenceTeaching?.length?'teaching':'working', delivery:window.ictlAnswerDelivery?.mode(page),structures:work.referenceTeaching, title: work.title || page.title, diagram, showDiagramAtQuestion:!!work.diagramAtQuestion,
        lines: work.steps.slice(0, index).map(s => s.line), answer: answer ? work.answer : '', answerLabel: work.alabel || 'Answer' });
      for (const part of chunks(question.replace(/<i>\s*(?:Question|Practice task|Swali|Jizoeze)\s*<\/i>/gi, ''))) beats.push({ ...part, title: part.title || 'Question', label: 'Read the question', visual: visual(0, false) });
      if(window.ictlAnswerDelivery?.mode(page)!=='direct')work.steps.forEach((step, i) => {
        for (const part of chunks(`<p>${step.line}</p>${step.why ? `<p>${step.why}</p>` : ''}`)) beats.push({ ...part, title: 'Step ' + (i + 1), label: work.title || 'Worked example', visual: visual(i + 1, false) });
      });
      const direct=window.ictlAnswerDelivery?.mode(page)==='direct',answerLabel=ctx.folder==='kiswahili'?'Jibu':'Answer';
      const socialStudiesPoints=ctx.grade===9&&ctx.folder==='social-studies'&&!/<(?:table|figure|svg)\b/i.test(work.answer||'');
      const grouped=direct&&window.ictlWordAnswers&&(socialStudiesPoints||work.answerComplete||/class=["'][^"']*\bcomplete-answer\b/.test(work.answer||''));
      const answerParts=grouped?ictlWordAnswers.groups(page,ictlAnswerDelivery).flatMap(section=>{
        const html='<ul>'+section.items.map(line=>{const match=/^([^:]{1,55}):\s*(.+)$/.exec(line);return '<li>'+(match?'<strong>'+esc(match[1])+':</strong> '+esc(match[2]):esc(line))+'</li>';}).join('')+'</ul>';
        return chunks(html).map(part=>({...part,sectionHeading:section.heading}));
      }):chunks(work.answer);
      for(const part of answerParts)beats.push({...part,title:direct?answerLabel+(part.sectionHeading?' · '+part.sectionHeading:''):work.alabel||'Answer',label:direct?answerLabel:work.title||'Worked example',visual:direct?{...visual(0,true),lines:[],answerLabel}:visual(work.steps.length,true)});
    } else {
      (page.steps || []).forEach(step => {
        for (const part of (wholeSteps?[{html:step.t,caption:plain(step.t),title:''}]:chunks(step.t))) {
          let visual = gallery(page, step, part, ctx, rule);
          if (/^(?:german|french|arabic|mandarin|kiswahili|english)$/.test(ctx.folder) && /key words|phrases|vocabulary|msamiati/i.test(page.title)) {
            const pairs = [...part.caption.matchAll(/([^,;()]+?)\s*\(([^()]+)\)/gu)].map(m => [m[1].replace(/^.*?(?:More words:|theme:)/i, '').trim(), m[2].trim()]).filter(p => p[0] && p[1] && p.every(v => v.length < 120));
            if (pairs.length) visual = { kind: 'pairs', items: pairs.slice(0, 4) };
          }

          beats.push({ ...part, title: part.title || page.title, label: 'Notes', visual: visual.kind === 'none' ? concept(part) : visual });
        }
      });
    }
    const story = { beats, answerMode:page.work?window.ictlAnswerDelivery?.mode(page):undefined }; if(!wholeSteps)stories.set(page, story); return story;
  }
  function workImage(block, ctx) {
    const key = ctx.grade + '|' + ctx.folder + '|' + (ctx.mod?.id || '') + '|' + normalize(block.q || '');
    return Object.hasOwn(evidence?.workByQuestion || {}, key) ? { known: true, image: evidence.workByQuestion[key] } : { known: false, image: null };
  }
  function filterTeaching(data,owner,content,title='') {
    if(data.kind!=='boardfig')return data;
    const ctx=context(owner),source=ctx.topic?.items.flatMap(i=>i.pages||[]).find(p=>p.type==='board'&&p.title===data.src?.page);
    const prefix=ctx.grade+'|'+ctx.folder+'|'+(ctx.mod?.id||'')+'|';
    if(!questionIndexes.has(prefix))questionIndexes.set(prefix,Object.entries(evidence?.workByQuestion||{}).filter(([key])=>key.startsWith(prefix)).map(([key,image])=>[key.slice(prefix.length),image]));
    const words=normalize(content+' '+(owner.work?owner.steps?.[0]?.t||'':'')),known=questionIndexes.get(prefix).find(([q])=>q.length>15&&words.includes(q));
    const trusted=[...(known?.[1]?[known[1]]:[]),...(owner.visualSupport||[]),...(owner.reviewedPictures||[]),...(source?.reviewedPictures||[])];
    const original=data.ops||[],removed=original.filter(op=>op.o==='im'&&!allowed(op.src,content,ctx,{explicit:!op.blend,authoredFigure:true,authoredDrawing:!!source?.ld,heading:title+' '+owner.title,trusted}));
    if(!removed.length)return data;
    const ops=original.filter((op,i)=>!removed.includes(op)&&!(op.o==='w'&&op.blend&&removed.includes(original[i-1])));
    const drawing=ops.some(op=>op.o==='im'||op.o==='ln'&&(op.a?.[1]>120||op.b?.[1]>120)||!['w','ln','bx','wait','clear'].includes(op.o));
    // Avoid a frame of labels around an illustration that was rejected.
    return drawing?{...data,ops}:null;
  }
  function filterBoard(page) {
    const ctx = context(page); let change = false, currentWork = null, preceding = page.title;
    const prefix = ctx.grade + '|' + ctx.folder + '|' + (ctx.mod?.id || '') + '|';
    if (!questionIndexes.has(prefix)) questionIndexes.set(prefix, Object.entries(evidence?.workByQuestion || {}).filter(([key]) => key.startsWith(prefix)).map(([key, image]) => [key.slice(prefix.length), image]));
    const questions = questionIndexes.get(prefix);
    const beats = page.beats.map(beat => {
      const images = beat.ops.filter(op => op.o === 'im');
      const imageLabel = (op, image) => op.o === 'w' && (evidence?.assets?.[image.src]?.labels || [evidence?.assets?.[image.src]?.label]).some(label => label && normalize(label) === normalize(op.t));
      const pictureOnly = beat.photo && /^(?:Look at (?:this picture|the picture|these pictures)|Pictures for this part|Tazama picha|Picha za sehemu hii)/.test(beat.say || '');
      const text = pictureOnly ? preceding : (beat.full || beat.say || '') + ' ' + beat.ops.filter(op => op.o === 'w' && !op.blend && !images.some(image => imageLabel(op, image))).map(op => op.t).join(' ');
      if (!pictureOnly) preceding = text;
      const normalizedText = normalize(text);
      const question = questions.find(([q]) => q.length > 15 && normalizedText.includes(q));
      if (question) currentWork = question;
      else if (/worked example \d|mfano \d|guided practice \d|jizoeze \d/i.test(beat.say || '')) currentWork = null;
      let ops = beat.ops.map(op => {
        if (op.o === 'im' && /^g[789]c_/.test(op.src) && currentWork?.[1] && op.src !== currentWork[1]) { change = true; return { ...op, src: currentWork[1] }; }
        return op;
      });
      const removed = ops.filter(op => op.o === 'im' && !allowed(op.src, text, ctx, { explicit: !op.blend, authoredFigure:true, authoredDrawing:!!page.ld, heading: page.title, trusted: [...(currentWork?.[1] ? [currentWork[1]] : []),...(page.visualSupport||[]),...(page.reviewedPictures||[])] }));
      if (!removed.length) return ops.some((op, i) => op !== beat.ops[i]) ? { ...beat, ops } : beat;
      change = true;
      ops = ops.filter(op => !removed.includes(op) && !(op.blend && removed.some(r => r.blend)) && !((beat.photo || op.blend) && removed.some(image => imageLabel(op, image) && op.y >= image.y + image.h - 12 && op.y <= image.y + image.h + 90)));
      if (beat.photo && !ops.some(op => op.o === 'im') && /^(?:Look at (?:this picture|the picture|these pictures)|Pictures for this part|Tazama picha|Picha za sehemu hii)/.test(beat.say || '')) return null;
      return { ...beat, ops };
    }).filter(Boolean);
    const filtered=change?{...page,beats}:page,result=window.ictlParts?.board(filtered)||filtered;
    return window.ictlAnswerDelivery?.board(result,ctx)||result;
  }
  function filterRevision(page) {
    const ctx = context(page), result = structuredClone(page);
    function section(section) {
      if (!Array.isArray(section.b)) return;
      let preceding = section.title || '';
      section.b = section.b.filter(block => {
        if(block.k==='wk')window.ictlAnswerDelivery?.revision(block,ctx);
        // A labelled figure is one authored teaching object. Its part names
        // describe the picture, so a lexical photo filter cannot remove just
        // that picture and leave numbered callouts floating in an empty box.
        if (block.k === 'lab' && block.img && block.labels?.length) return true;
        const body = JSON.stringify(Object.fromEntries(Object.entries(block).filter(([k]) => !['img','imgs','cap'].includes(k))));
        const text = block.k === 'fig' ? preceding : plain(body);
        if (typeof block.img === 'string') {
          const example = workImage(block, ctx);
          const replacement = example.known ? example.image : allowed(block.img, text, ctx, { explicit: true, authoredFigure:true, trusted:[...(block.visualSupport||[]),...(page.reviewedPictures||[])] }) ? block.img : null;
          if (replacement) block.img = replacement; else delete block.img;
        }
        if (Array.isArray(block.imgs)) {
          block.imgs = block.imgs.filter(image => allowed(image.img, text, ctx, { explicit: true, authoredFigure:true, trusted:[...(block.visualSupport||[]),...(page.reviewedPictures||[])] }));
          if (block.k === 'fig' && !block.imgs.length) return false;
        }
        if (block.k !== 'fig') preceding = text;
        return true;
      });
    }
    (result.sections || []).forEach(section);
    return result;
  }
  window.ictlJssNotes = window.ictlGrade8Notes = { isJss, isGrade8, make, context, allowed, filterTeaching, filterBoard, filterRevision, chunks };
  for (const [type, filter] of [['board', filterBoard], ['revnotes', filterRevision]]) {
    const original = kinds[type];
    if (original) kinds[type] = (page, view, api) => original(isJss() ? filter(page) : page, view, api);
  }
})();
