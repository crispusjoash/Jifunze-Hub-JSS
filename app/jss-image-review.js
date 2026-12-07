(function () {
  const $ = id => document.getElementById(id), frame = $('engine');
  const make = (tag, text, cls) => { const n = document.createElement(tag); if (text !== undefined) n.textContent = text; if (cls) n.className = cls; return n; };
  const action = (text, fn) => { const b = make('button', text); b.type = 'button'; b.onclick = fn; return b; };
  const clean = html => { const n = make('div'); n.innerHTML = html || ''; return n.textContent.replace(/\s+/g, ' ').trim(); };
  let records = [], page = 0, api, index, loaded = false;
  let marks = {}; try { marks = JSON.parse(localStorage.getItem('jss-image-review-marks') || '{}'); } catch (_) {}
  const status = ref => marks[ref]?.status || 'unreviewed';
  function mark(ref, value, note) {
    marks[ref] = { status: value, note: note ?? marks[ref]?.note ?? '', updated: new Date().toISOString() };
    try { localStorage.setItem('jss-image-review-marks', JSON.stringify(marks)); } catch (_) { $('progress').textContent = 'Browser storage is full. Download your review to keep it.'; }
  }
  async function db() {
    return new Promise((resolve, reject) => { const r = indexedDB.open('jss-image-review', 1); r.onupgradeneeded = () => r.result.createObjectStore('catalog'); r.onsuccess = () => resolve(r.result); r.onerror = () => reject(r.error); });
  }
  async function cache(value) {
    try {
      const connection = await db();
      return await new Promise((resolve, reject) => {
        const tx = connection.transaction('catalog', value ? 'readwrite' : 'readonly'), store = tx.objectStore('catalog');
        const r = value ? store.put({ version: index.version, records: value }, 'current') : store.get('current');
        r.onsuccess = () => resolve(r.result); r.onerror = () => reject(r.error); tx.oncomplete = () => connection.close();
      });
    } catch (_) { return null; }
  }
  function relevantUses(record) {
    return record.uses.filter(use => (!$('grade').value || String(use.grade) === $('grade').value) && (!$('subject').value || use.folder === $('subject').value) &&
      ($('usage').value === 'all' || $('usage').value === 'hidden' ? $('usage').value === 'all' || !use.visible : use.visible));
  }
  function filtered() {
    const search = $('search').value.toLocaleLowerCase().trim();
    return records.map(record => ({ ...record, shown: relevantUses(record) })).filter(record => record.shown.length &&
      (!$('status').value || status(record.ref) === $('status').value) && ($('usage').value !== 'reused' || record.shown.length >= 8) &&
      (!search || (record.ref + ' ' + record.label + ' ' + record.shown.map(u => u.title + ' ' + u.topic + ' ' + u.caption).join(' ')).toLocaleLowerCase().includes(search)));
  }
  function render() {
    const list = filtered(), pages = Math.max(1, Math.ceil(list.length / 48)); page = Math.min(page, pages - 1);
    $('grid').replaceChildren();
    for (const record of list.slice(page * 48, (page + 1) * 48)) {
      const card = make('article', undefined, 'card ' + status(record.ref)), thumb = action('', () => detail(record)); thumb.className = 'thumb';
      const img = make('img'); img.src = record.preview || api.__imgSrc(record.ref); img.alt = record.label || record.ref; img.loading = 'lazy';
      img.onerror = () => { card.classList.add('broken'); img.alt = 'Image could not load: ' + record.ref; };
      thumb.append(img); card.append(thumb, make('h3', record.label || record.ref));
      const use = record.shown[0]; card.append(make('span', `${record.shown.length} lesson pages`, 'badge'), make('p', `Grade ${use.grade} · ${use.folder.replaceAll('-', ' ')}`, 'context'), make('p', use.title), make('p', use.caption.slice(0, 150)));
      const actions = make('div', undefined, 'actions');
      for (const [value, text] of [['reviewed', 'Looks right'], ['flagged', 'Flag issue'], ['unreviewed', 'Reset']]) actions.append(action(text, () => { mark(record.ref, value); render(); }));
      const note = make('textarea'); note.placeholder = 'Describe a mismatch or clipped label…'; note.setAttribute('aria-label', 'Review note for ' + record.ref); note.value = marks[record.ref]?.note || '';
      note.onchange = () => { mark(record.ref, note.value.trim() ? 'flagged' : status(record.ref), note.value); card.className = 'card ' + status(record.ref); };
      card.append(actions, note); $('grid').append(card);
    }
    $('previous').disabled = page === 0; $('next').disabled = page + 1 >= pages; $('page').textContent = `${page + 1} / ${pages} · ${list.length} images`;
    if (loaded) $('progress').textContent = `Ready: ${records.length} unique images across Grades 7, 8 and 9. Review marks are saved in this browser.`;
  }
  function detail(record) {
    $('detail-title').textContent = record.label || record.ref; $('detail-image').src = record.preview || api.__imgSrc(record.ref); $('detail-image').alt = record.label || record.ref;
    $('occurrences').replaceChildren();
    for (const use of record.shown) {
      const article = make('article'); article.append(make('strong', `Grade ${use.grade} · ${use.folder.replaceAll('-', ' ')} · ${use.section}`), make('p', use.topic + ' — ' + use.title), make('p', use.caption), make('small', use.visible ? 'Shown in this lesson' : 'Omitted by the relevance filter'), action('Open lesson', () => preview(use))); $('occurrences').append(article);
    }
    $('detail').showModal();
  }
  async function preview(use) {
    try {
      const module = await (await fetch(`../content/grade${use.grade}/${use.folder}/${use.file}`)).json();
      const subject = api.ictl.SUBJECTS.find(s => s.base.includes(`/grade${use.grade}/${use.folder}/`));
      $('preview').showModal(); api.ictl.setSubject(subject); api.ictl.ctx.mod = module;
      const page = module.topics[use.ti].items[use.ii].pages[use.pi]; api.playLesson(module, { pages: [page] }, use.title, () => {});
    } catch (error) { $('progress').textContent = 'Could not open lesson: ' + error.message; }
  }
  const refs = value => {
    const result = new Set();
    function visit(v) {
      if (Array.isArray(v)) v.forEach(visit);
      else if (v && typeof v === 'object') for (const [key, child] of Object.entries(v)) {
        if (['img', 'src', 'pic', 'diagram'].includes(key) && typeof child === 'string' && !child.startsWith('char:')) result.add(child);
        else if (child && typeof child === 'object') visit(child);
      }
    } visit(value); return result;
  };
  async function scan() {
    const all = new Map(); let next = 0, finished = 0;
    async function worker() {
      while (next < index.entries.length) {
        const entry = index.entries[next++], response = await fetch(`../content/grade${entry.grade}/${entry.folder}/${entry.file}`);
        if (!response.ok) throw Error('Missing module ' + entry.file);
        const module = await response.json();
        const subject = api.ictl.SUBJECTS.find(s => s.base.includes(`/grade${entry.grade}/${entry.folder}/`));
        if (module.topics && subject) {
          api.ictl.setSubject(subject); api.ictl.ctx.mod = module;
          module.topics.forEach((topic, ti) => topic.items.forEach((item, ii) => (item.pages || []).forEach((page, pi) => {
            if (!['npad', 'board', 'revnotes'].includes(page.type)) return;
            let shown = page.ptWalkthrough || page.learningModel ? {} : page.type === 'npad' ? api.ictlJssNotes.make(page) : page.type === 'board' ? api.ictlJssNotes.filterBoard(page) : api.ictlJssNotes.filterRevision(page);
            if(page.guidedPractice&&api.ictlTopicWorkspace){
              const images=topic.items.flatMap(item=>item.pages||[]).filter(p=>p.type==='npad'&&!p.work).flatMap(p=>api.ictlTopicWorkspace.sections(p).flatMap(unit=>{const mode=api.ictlTopicWorkspace.presentation(unit,p);return mode.kind==='gallery'?mode.images:[]}));
              shown={beats:[{caption:page.guidedPractice.goal,visual:{kind:'gallery',items:images}}]};
            }
            if(page.type==='npad'&&!page.work&&!page.ptWalkthrough&&!page.learningModel&&api.ictlTopicWorkspace){
              const modes=api.ictlTopicWorkspace.sections(page).map(unit=>({unit,mode:api.ictlTopicWorkspace.presentation(unit,page)}));
              shown={beats:modes.map(({unit,mode})=>({caption:clean(unit.html),visual:mode.kind==='gallery'?{kind:'gallery',items:mode.images}:{} }))};
            }
            if(page.learningModel&&api.ictlLessonModels){
              const ref='model:lesson:'+entry.grade+':'+entry.folder+':'+entry.file+':'+ti+':'+ii+':'+pi;
              let svg=api.ictlLessonModels.svg(page.learningModel);
              const sheet=[...api.document.styleSheets].find(sheet=>sheet.href?.endsWith('lesson-models.css'));
              const styles=sheet?[...sheet.cssRules].map(rule=>rule.cssText).join('\n'):'';
              svg=svg.replace('<svg ','<svg class="lm-art" ').replace('>','><style>'+styles+'</style>');
              all.set(ref,{ref,label:page.title+' · '+page.learningModel.type,preview:'data:image/svg+xml;charset=utf-8,'+encodeURIComponent(svg),uses:[{...entry,ti,ii,pi,title:page.title,topic:topic.title,section:item.title||item.id,caption:'Interactive '+page.learningModel.type+' model with original lesson instructions.',visible:true}]});
            }
            if (page.ptWalkthrough && api.ictlPtArt) {
              const ref = 'model:pretech:' + entry.grade + ':' + entry.file + ':' + ti + ':' + pi;
              const state = {index:0,power:true,safe:false,removed:false,equipped:false,action:'',blocked:false,ramCleared:false,protectedKeys:new Set(),desktop:{on:true,saved:false,text:''}};
              let svg = api.ictlPtArt.draw(page.ptWalkthrough,state,page,0).replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ');
              const sheet = [...api.document.styleSheets].find(sheet => sheet.href?.endsWith('pretech-strand1.css'));
              const styles = sheet ? [...sheet.cssRules].map(rule => rule.cssText).join('\n') : '';
              svg = svg.replace('>', '><style>' + styles + '</style>');
              const preview = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(svg);
              all.set(ref,{ref,label:page.ptWalkthrough.title+(page.work?' · '+page.title:''),preview,uses:[{...entry,ti,ii,pi,title:page.title,topic:topic.title,section:item.title||item.id,caption:page.work?clean((page.steps?.[0]?.t||'').split('<p class="wk-go">')[0]):page.ptWalkthrough.intro,visible:true}]});
            }
            const visible = refs(shown), source = refs(page);
            for (const ref of new Set([...visible, ...source])) {
              const asset = api.ictlJssVisuals.assets[ref]; if (!asset || asset.exists === false) continue;
              if (!all.has(ref)) all.set(ref, { ref, label: asset.label || asset.labels?.[0] || '', uses: [] });
              const matching = page.type === 'npad' && shown.beats ? shown.beats.filter(b => refs(b.visual).has(ref)).map(b => b.caption).join(' ') : '';
              const caption = matching || (page.steps || []).map(s => clean(s.t)).join(' ') || (page.beats || []).map(b => b.say).join(' ') || clean(JSON.stringify(page.sections || []));
              all.get(ref).uses.push({ ...entry, ti, ii, pi, title: page.title, topic: topic.title, section: item.title || item.id, caption: caption.slice(0, 800), visible: visible.has(ref) });
            }
          })));
        }
        finished++; $('progress').textContent = `Checking lesson images: ${finished} / ${index.entries.length} modules…`;
        if (finished % 30 === 0) { records = [...all.values()]; render(); }
      }
    }
    await Promise.all(Array.from({ length: 16 }, () => worker())); records = [...all.values()].sort((a, b) => b.uses.length - a.uses.length); await cache(records);
  }
  $('previous').onclick = () => { page--; render(); }; $('next').onclick = () => { page++; render(); };
  for (const id of ['grade', 'subject', 'status', 'usage']) $(id).onchange = () => { page = 0; render(); };
  $('search').oninput = () => { page = 0; render(); };
  $('close-detail').onclick = () => $('detail').close(); $('close-preview').onclick = () => { api.document.querySelector('.sn-pause')?.textContent === 'Pause' && api.document.querySelector('.sn-pause').click(); $('preview').close(); };
  $('export').onclick = () => {
    const review = records.filter(r => marks[r.ref]).map(r => ({ ...r, review: marks[r.ref] }));
    const url = URL.createObjectURL(new Blob([JSON.stringify({ exported: new Date().toISOString(), review }, null, 2)], { type: 'application/json' }));
    const a = make('a'); a.href = url; a.download = 'jss-image-review.json'; a.click(); setTimeout(() => URL.revokeObjectURL(url), 1000);
  };
  async function start() {
    index = await (await fetch('jss-review-index.json')).json();
    for (const folder of [...new Set(index.entries.map(e => e.folder))].sort()) { const o = make('option', folder.replaceAll('-', ' ')); o.value = folder; $('subject').append(o); }
    if (!frame.contentWindow?.ictlJssNotes) await new Promise(resolve => frame.addEventListener('load', resolve, { once: true }));
    api = frame.contentWindow; if (!api.ictlJssNotes) throw Error('JSS lesson tools did not load');
    const saved = await cache();
    if (saved?.version === index.version) records = saved.records; else await scan();
    loaded = true; render(); window.jssReview = { records, filtered, status, mark };
  }
  start().catch(error => { $('progress').textContent = 'Review could not load: ' + error.message + '. Refresh to retry.'; console.error(error); });
})();
