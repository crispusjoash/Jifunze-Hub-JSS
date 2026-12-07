// Silent, data-driven notes scenes. A page opts in with story.beats; existing notes remain available as the fallback.
(function () {
  let active = null;
  const svg = (body, label) => `<svg viewBox="0 0 560 360" role="img" aria-label="${esc(label)}" xmlns="http://www.w3.org/2000/svg">${body}</svg>`;
  const text = (x, y, value, cls = '', extra = '') => `<text x="${x}" y="${y}" class="${cls}" ${extra}>${esc(value)}</text>`;
  const signed = (n) => n > 0 ? '+' + n.toLocaleString('en-KE') : n < 0 ? '−' + Math.abs(n).toLocaleString('en-KE') : '0';

  function building() {
    let rows = '';
    for (let floor = 5; floor >= -3; floor--) {
      const y = 48 + (5 - floor) * 31;
      rows += `<g class="sn-floor" data-floor="${floor}"><rect x="150" y="${y}" width="185" height="29" rx="4"/>${text(169, y + 21, floor === 0 ? 'Ground · 0' : 'Floor ' + signed(floor))}</g>`;
    }
    return svg(`<rect x="137" y="28" width="278" height="315" rx="16" fill="#eae3fa"/><path d="M126 204H433" stroke="#9782bb" stroke-dasharray="5 6"/>${rows}<rect x="347" y="47" width="49" height="278" rx="9" fill="#d5c7ef"/><g class="sn-lift"><rect x="350" y="48" width="43" height="29" rx="5" fill="#6834b4"/><path d="M371 53v20" stroke="#fff" stroke-width="2"/><circle cx="386" cy="62" r="2" fill="#ffd367"/></g>${text(30, 115, 'UP', 'sn-svg-small')}${text(30, 140, '+', 'sn-svg-sign')}${text(30, 273, 'DOWN', 'sn-svg-small')}${text(30, 301, '−', 'sn-svg-sign')}${text(444, 224, '0', 'sn-ground')}${text(430, 249, 'Ground', 'sn-svg-small')}${text(280, 355, 'Floors are measured from ground level', 'sn-svg-foot', 'text-anchor="middle"')}`, 'A lift moving between floors above and below ground');
  }

  function temperature() {
    let ticks = '';
    for (let t = -10; t <= 30; t += 10) {
      const y = 282 - (t + 10) * 5;
      ticks += `<path d="M226 ${y}h22" stroke="#b6a9d0" stroke-width="3"/>${text(207, y + 6, String(t).replace('-', '−') + '°', 'sn-svg-small', 'text-anchor="end"')}`;
    }
    return svg(`<rect x="255" y="51" width="53" height="246" rx="26" fill="#f0ecf8" stroke="#b9a5db" stroke-width="4"/><circle cx="281" cy="302" r="35" fill="#e7dcf6" stroke="#b9a5db" stroke-width="4"/><rect class="sn-mercury" x="270" y="132" width="22" height="150" rx="11" fill="#7550c4"/><circle cx="281" cy="302" r="24" fill="#7550c4"/>${ticks}<path d="M226 232h102" stroke="#cabfdd" stroke-dasharray="5 5"/>${text(370, 155, '', 'sn-reading')}${text(370, 189, 'degrees Celsius', 'sn-svg-small')}${text(281, 355, 'Below 0°C means a negative temperature', 'sn-svg-foot', 'text-anchor="middle"')}`, 'A thermometer showing temperatures above and below zero');
  }

  function money() {
    return svg(`<circle cx="282" cy="179" r="137" fill="#f5eddb"/><g class="sn-wallet"><rect x="127" y="103" width="288" height="166" rx="28" fill="#6c43a9"/><path d="M151 102V82q0-15 17-15h206v39" fill="#9e7bd0"/><rect x="320" y="145" width="112" height="70" rx="15" fill="#48266f"/><circle cx="349" cy="180" r="9" fill="#ffdb7e"/>${text(220, 153, 'KSh', 'sn-wallet-ksh', 'text-anchor="middle"')}</g>${text(280, 225, '', 'sn-money-value', 'text-anchor="middle"')}${text(280, 317, '', 'sn-money-label', 'text-anchor="middle"')}`, 'A wallet and a signed money balance');
  }

  function sea() {
    return svg(`<path d="M23 213L151 41l116 172" fill="#c5b1e5"/><path d="M110 96l41-55 39 58-38-14z" fill="#fff"/><path d="M0 212q35-14 70 0t70 0t70 0t70 0t70 0t70 0t70 0t70 0v148H0z" fill="#dceff5"/><path d="M0 212h560" stroke="#7cbdce" stroke-width="3"/>${text(350, 201, 'Sea level = 0', 'sn-svg-small')}<g class="sn-above"><circle cx="151" cy="109" r="8" fill="#6538a7"/>${text(200, 93, '', 'sn-sea-value')}</g><g class="sn-below"><circle cx="300" cy="281" r="9" fill="#175a82"/><path d="M310 279l27-13m-27 15l26 14m-15-20l-7 21" stroke="#175a82" stroke-width="7" stroke-linecap="round"/>${text(349, 297, '', 'sn-depth-value')}</g>${text(25, 345, 'Illustration, not to scale', 'sn-svg-foot')}`, 'Heights above sea level and depths below sea level');
  }

  function overview() {
    return `<div class="sn-overview"><div>${svg('<path d="M180 320V90h200v230" fill="#bda5e1"/><path d="M200 130h160m-160 55h160m-160 55h160" stroke="#fff" stroke-width="10"/>', 'A building with several floors')}<b>Floors</b></div><div>${svg('<rect x="135" y="125" width="290" height="170" rx="35" fill="#6c43a9"/><rect x="320" y="180" width="120" height="60" rx="12" fill="#d9b6fa"/><circle cx="350" cy="210" r="10" fill="#fff"/>', 'A wallet')}<b>Money</b></div><div>${svg('<rect x="255" y="48" width="50" height="250" rx="25" fill="#dfd1f2"/><path d="M280 105v190" stroke="#7050b4" stroke-width="22" stroke-linecap="round"/><circle cx="280" cy="294" r="37" fill="#7050b4"/>', 'A thermometer')}<b>Temperature</b></div></div>`;
  }

  const artwork = { building, temperature, money, sea, overview };
  function paint(stage, visual, previousKind, page) {
    const kind = visual.kind || 'tiles';
    const fresh = kind !== previousKind || ['tiles', 'gallery', 'working', 'teaching', 'none', 'concept', 'pairs', 'leaf'].includes(kind);
    if (fresh) {
      stage._imageResize?.disconnect();
      stage.innerHTML = kind === 'tiles' ? '<div class="sn-tiles"></div>' : ['gallery', 'working', 'teaching', 'none', 'concept', 'pairs', 'leaf'].includes(kind) ? '' : (artwork[kind] || overview)();
      stage.classList.remove('sn-arrive'); void stage.offsetWidth; stage.classList.add('sn-arrive');
    }
    stage.closest('.silent-notes')?.classList.toggle('sn-text-only', kind === 'none');
    if (kind === 'teaching') {
      window.ictlTeachingStructures.render(stage,visual.structures);
    } else if (kind === 'gallery') {
      const gallery = el('div', 'sn-gallery sn-gallery-' + visual.items.length);
      const fits = new Map();
      stage._imageResize = new ResizeObserver(entries => entries.forEach(entry => fits.get(entry.target)?.()));
      for (const item of visual.items) {
        const figure = el('figure', 'sn-figure'), media = el('div', 'sn-media'), image = document.createElement('img');
        image.src = window.__imgSrc(item.img); image.alt = item.label || 'Lesson illustration'; image.draggable = false;
        const fit = () => {
          const ratio = (image.naturalWidth || 1) / (image.naturalHeight || 1);
          const caption = figure.querySelector('figcaption');
          const height = Math.max(1, figure.clientHeight - (caption ? caption.getBoundingClientRect().height + 8 : 0));
          const width = Math.min(figure.clientWidth, height * ratio);
          media.style.width = width + 'px';
          media.style.height = width / ratio + 'px';
          media.style.aspectRatio = String(ratio);
        };
        fits.set(figure, fit); stage._imageResize.observe(figure);
        image.onload = fit;
        image.onerror = () => { figure.remove(); if (stage.dataset.visual === 'gallery' && !stage.querySelector('figure')) stage.closest('.silent-notes')?.classList.add('sn-text-only'); };
        media.append(image); figure.append(media);
        if (item.label || item.stages?.length) {
          const cap = el('figcaption'); cap.textContent = item.label || ''; cap.dir = 'auto'; figure.append(cap);
          if (item.stages?.length > 1) {
            const build = el('button', 'sn-build-diagram', 'Build this diagram'); build.type = 'button';
            let stage = -1;
            build.onclick = () => {
              stage++;
              if (stage >= item.stages.length) { stage = -1; image.src = window.__imgSrc(item.img); build.textContent = 'Build this diagram'; }
              else { image.src = window.__imgSrc(item.stages[stage]); build.textContent = stage === item.stages.length - 1 ? 'Show complete diagram' : 'Reveal next part — ' + (stage + 1) + ' of ' + item.stages.length; }
              build.setAttribute('aria-label', stage < 0 ? 'Build this diagram' : 'Diagram stage ' + (stage + 1) + ' of ' + item.stages.length); requestAnimationFrame(fit);
            };
            cap.append(document.createElement('br'), build);
          }
        }
        if (item.ring) {
          const ring = el('i', 'sn-image-ring'); ring.style.cssText = `left:${item.ring.x * 100}%;top:${item.ring.y * 100}%;width:18%;aspect-ratio:1`; media.append(ring);
        }
        gallery.append(figure); requestAnimationFrame(fit);
      }
      stage.append(gallery);
    } else if (kind === 'leaf') {
      const wrap = el('div', 'sn-leaf-model');
      wrap.innerHTML = `<svg viewBox="0 0 600 340" role="img" aria-label="External parts of a leaf"><path class="leaf-blade" d="M270 265C90 235 120 95 275 45C430 95 450 225 270 265Z" fill="#d8edce" stroke="#4f8750" stroke-width="3"/><path class="leaf-midrib" d="M270 275L275 52" fill="none" stroke="#3c7543" stroke-width="5"/><path class="leaf-veins" d="M273 110L220 97M273 143L195 122M272 177L185 155M272 210L207 186M274 110L329 98M273 143L352 122M273 177L365 155M272 210L344 185" fill="none" stroke="#83a66f" stroke-width="3"/><path class="leaf-petiole" d="M270 263L267 317" stroke="#7d8443" stroke-width="8"/><g stroke="#9987ab" stroke-width="1.5" fill="none"><path d="M170 155H63V140"/><path d="M278 150H470V135"/><path d="M320 94H464V70"/><path d="M180 215L66 245"/><path d="M267 293H448"/></g><g class="leaf-label" role="button" tabindex="0" data-part="blade"><text x="25" y="130">Lamina (blade)</text></g><g class="leaf-label" role="button" tabindex="0" data-part="midrib"><text x="474" y="138">Midrib</text></g><g class="leaf-label" role="button" tabindex="0" data-part="veins"><text x="469" y="71">Veins</text></g><g class="leaf-label" role="button" tabindex="0" data-part="blade"><text x="22" y="263">Leaf margin</text></g><g class="leaf-label" role="button" tabindex="0" data-part="petiole"><text x="455" y="298">Petiole</text></g></svg>`;
      const info = el('p', 'sn-leaf-detail', 'Select a label to locate that part of the leaf.'); info.setAttribute('role', 'status'); wrap.append(info);
      const descriptions = { blade: 'The lamina is the broad, flat leaf blade. Its outer edge is the leaf margin.', midrib: 'The midrib runs along the middle of the leaf.', veins: 'The veins branch through the leaf blade.', petiole: 'The petiole is the stalk joining the leaf to the stem.' };
      for (const label of wrap.querySelectorAll('[data-part]')) {
        const activate = () => { wrap.querySelectorAll('.leaf-active').forEach(n => n.classList.remove('leaf-active')); wrap.querySelector('.leaf-' + label.dataset.part)?.classList.add('leaf-active'); info.textContent = descriptions[label.dataset.part]; };
        label.onclick = activate; label.setAttribute('aria-label', label.textContent); label.onkeydown = event => { if (event.key === 'Enter' || event.key === ' ') { event.preventDefault(); activate(); } };
      }
      stage.append(wrap);
    } else if (kind === 'pairs') {
      const grid = el('div', 'sn-pairs');
      grid.append(el('p', 'sn-pair-instruction', 'Select a card to reveal its matching expression.'));
      for (const [front, back] of visual.items || []) {
        const card = el('button', 'sn-pair'); card.type = 'button'; card.setAttribute('aria-expanded', 'false');
        const first = el('span', 'sn-pair-front', front), second = el('span', 'sn-pair-back', back); first.dir = second.dir = 'auto';
        second.hidden = true; card.append(first, second);
        card.onclick = () => { second.hidden = !second.hidden; card.classList.toggle('revealed', !second.hidden); card.setAttribute('aria-expanded', String(!second.hidden)); };
        grid.append(card);
      }
      stage.append(grid);
    } else if (kind === 'concept') {
      const cards = el('div', 'sn-concepts');
      for (const [i, value] of (visual.items || []).entries()) {
        const card = el('div', 'sn-concept-card'); card.dir = 'auto'; card.textContent = value;
        card.style.setProperty('--tile-delay', i * 140 + 'ms'); cards.append(card);
      }
      stage.append(cards);
      requestAnimationFrame(() => {
        let size = 23;
        while (cards.scrollHeight > cards.clientHeight + 2 && size > 16) cards.style.fontSize = --size + 'px';
      });
    } else if (kind === 'working') {
      const work = el('div', 'sn-working');
      const title = el('div', 'sn-working-title'); title.textContent = visual.title; work.append(title);
      if (visual.diagram && (visual.showDiagramAtQuestion || !stage.closest('.silent-notes')?.classList.contains('sn-guided') || visual.lines.length || visual.answer)) {
        const image = document.createElement('img'); image.className = 'sn-working-diagram'; image.src = window.__imgSrc(visual.diagram); image.alt = 'Diagram for this example. Open a larger view.'; image.onerror = () => image.remove();
        image.tabIndex=0;image.setAttribute('role','button');
        const open=()=>{const dialog=el('dialog','sn-diagram-detail'),close=el('button','','Back to lesson'),large=image.cloneNode();large.removeAttribute('role');large.removeAttribute('tabindex');close.type='button';close.onclick=()=>dialog.close();dialog.append(close,large);(stage.closest('.scene')||document.body).append(dialog);dialog.addEventListener('close',()=>{dialog.remove();if(image.isConnected)image.focus()},{once:true});dialog.showModal();close.focus()};image.onclick=open;image.onkeydown=e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();open()}};
        work.classList.toggle('sn-working-reference',!!visual.showDiagramAtQuestion);work.classList.toggle('sn-working-with-lines',!!visual.lines.length);work.append(image);
      }
      if (visual.lines.length) {
        const list = el('ol', 'sn-working-lines'); list.start = Math.max(1, visual.lines.length - 2);
        for (const line of visual.lines.slice(-3)) { const item = el('li'); item.innerHTML = line; list.append(item); }
        work.append(list);
      } else if(!visual.answer) { const hint = el('p', 'sn-working-hint'); hint.textContent = visual.delivery==='direct'?'Use Next to see the answer.':'Use Next to work through each step.'; work.append(hint); }
      if (visual.answer) { const answer = el('div', 'sn-working-answer'); answer.innerHTML = `<b>${esc(visual.answerLabel)}</b><div>${visual.answer}</div>`; work.append(answer); }
      stage.append(work); window.ictlTypeset?.(work);
    } else if (kind === 'building') {
      stage.querySelectorAll('.sn-floor').forEach(row => row.classList.toggle('on', +row.dataset.floor === visual.value));
      const lift = stage.querySelector('.sn-lift');
      if (fresh) { lift.style.transform = 'translateY(155px)'; void lift.getBoundingClientRect(); }
      lift.style.transform = `translateY(${(5 - Math.max(-3, Math.min(5, visual.value || 0))) * 31}px)`;
    } else if (kind === 'temperature') {
      const value = Math.max(-10, Math.min(30, visual.value || 0));
      const mercury = stage.querySelector('.sn-mercury');
      mercury.style.y = (282 - (value + 10) * 5) + 'px';
      mercury.style.height = ((value + 10) * 5) + 'px';
      stage.querySelector('.sn-reading').textContent = signed(visual.value || 0) + '°C';
    } else if (kind === 'money') {
      stage.querySelector('.sn-money-value').textContent = signed(visual.value || 0);
      stage.querySelector('.sn-money-label').textContent = visual.label || 'Money in and money out';
    } else if (kind === 'sea') {
      stage.querySelector('.sn-sea-value').textContent = visual.above === undefined ? '' : signed(visual.above) + ' m';
      stage.querySelector('.sn-depth-value').textContent = visual.below === undefined ? '' : signed(visual.below) + ' m';
      stage.querySelector('.sn-above').style.display = visual.above === undefined ? 'none' : '';
      stage.querySelector('.sn-below').style.display = visual.below === undefined ? 'none' : '';
      stage.querySelector('.sn-above').classList.toggle('sn-dim', visual.focus === 'below');
      stage.querySelector('.sn-below').classList.toggle('sn-dim', visual.focus === 'above');
    } else if (kind === 'tiles') {
      const tiles = stage.querySelector('.sn-tiles');
      for (const [i, item] of (visual.items || []).entries()) {
        const entry = typeof item === 'object' ? item : { label: String(item) };
        const tile = el('div', 'sn-tile'); tile.textContent = entry.label;
        tile.style.setProperty('--tile-delay', Math.min(i, 6) * 90 + 'ms');
        const selected = !visual.focus || visual.focus.includes(entry.label);
        tile.classList.toggle('sn-dim', !selected);
        if (visual.reveal) tile.classList.add(entry.integer === false ? 'sn-fraction' : 'sn-integer');
        tiles.append(tile);
      }
    }
    stage.dataset.visual = kind;
    return kind;
  }

  function render(page, view, story = page.story) {
    active?.dispose();
    const beats = story.beats;
    const subjectContext = window.ictl?.ctx?.subject, moduleContext = window.ictl?.ctx?.mod;
    const reference = /\/grade9\/pre-technical\//.test(subjectContext?.base || '') && /1-[123]$/.test(moduleContext?.id || '');
    // Notes cards are learner-paced throughout JSS, including the reference lessons.
    const guided = true;
    const sc = el('section', 'scene silent-notes'); sc.tabIndex = 0;
    sc.setAttribute('aria-label', page.title + ' — animated notes');
    const subject = window.ictl?.ctx?.subject;
    const chapter = story.chapter || `${subject?.title || 'Notes'} · Grade ${subject?.grade || 9}`;
    sc.innerHTML = `<header class="sn-heading"><div><span>${esc(chapter)}</span><h2 dir="auto">${esc(ictlLessonTitle(page.title))}</h2></div></header><div class="sn-layout"><article class="sn-caption" aria-live="polite"><span class="sn-kicker"></span><h3 dir="auto"></h3><div class="sn-copy" dir="auto"></div></article><div class="sn-picture"></div></div><div class="sn-controls"><button type="button" class="sn-pause">Pause</button><button type="button" class="sn-replay">↻ Replay</button><button type="button" class="sn-scene-toggle" aria-expanded="false">Scenes</button><nav class="sn-scenes" aria-label="Scene selection" hidden></nav><span class="sn-status"></span></div><div class="sn-progress" role="progressbar" aria-label="Current scene progress" aria-valuemin="0" aria-valuemax="100"><i></i></div>`;
    sc.classList.toggle('sn-guided', guided);
    view.append(sc); document.body.classList.add("notes-focus");
    const pageHeading = sc.querySelector('.sn-heading h2'); let headingSize = 26;
    while (pageHeading.scrollHeight > 48 && headingSize > 14) pageHeading.style.fontSize = --headingSize + 'px';
    const reduced = matchMedia('(prefers-reduced-motion: reduce)');
    const picture = sc.querySelector('.sn-picture'), caption = sc.querySelector('.sn-caption');
    const pause = sc.querySelector('.sn-pause'), replay = sc.querySelector('.sn-replay');
    const status = sc.querySelector('.sn-status'), progress = sc.querySelector('.sn-progress');
    if (guided) { pause.hidden = true; replay.textContent = 'Start again'; sc.setAttribute('aria-label', page.title + ' — guided walkthrough'); }
    const rail = sc.querySelector('.sn-scenes'), sceneToggle = sc.querySelector('.sn-scene-toggle');
    const closeScenes = () => { rail.hidden = true; sceneToggle.setAttribute('aria-expanded', 'false'); };
    sceneToggle.onclick = () => { rail.hidden = !rail.hidden; sceneToggle.setAttribute('aria-expanded', String(!rail.hidden)); };
    sc.addEventListener('keydown', event => { if (event.key === 'Escape' && !rail.hidden) { closeScenes(); sceneToggle.focus(); } });
    let index = 0, elapsed = 0, last = null, frame = null, disposed = false, ended = false, firstFrame = true;
    let playing = !guided && !reduced.matches && !document.hidden, kind = null;
    const duration = () => Math.max(6500, 2300 + beats[index].caption.length * 48);
    const animations = () => sc.getAnimations({ subtree: true });
    const fitCaption = () => {
      if (!sc.isConnected) return;
      const copy = caption.querySelector('.sn-copy');
      window.ictlCardFit?.refresh(copy);
    };
    const instruction = () => {
      const banner = document.getElementById('banner');
      if (banner) {
        banner.dataset.text = story.answerMode==='direct'?'Read the question, then use Next to see the answer.':guided ? 'Use Next to explore the next step. Click a diagram to build or inspect it.' : ended ? 'Scene complete. Replay or use Next to continue.' : playing ? 'Scenes play automatically. Pause to read, or use Next.' : 'Paused. Resume, Replay, or use Next to continue.';
        window.ictlStrip?.();
      }
    };
    const sync = () => {
      sc.classList.toggle('sn-paused', !playing); sc.classList.toggle('sn-reduced', reduced.matches);
      sc.dataset.state = ended ? 'ended' : playing ? 'playing' : 'paused';
      pause.textContent = ended ? 'Finished' : playing ? 'Pause' : 'Resume'; pause.disabled = ended;
      pause.setAttribute('aria-label', ended ? 'Animation finished' : playing ? 'Pause animation' : 'Resume animation');
      status.textContent = story.answerMode==='direct'?beats[index].title:guided ? `Step ${index + 1} of ${beats.length}` : ended ? 'Ready for Next →' : `${index + 1} / ${beats.length}`;
      instruction();
    };
    const setPlaying = value => {
      playing = value && !ended; last = null;
      animations().forEach(animation => {
        if (playing && animation.playState === 'paused') animation.play();
        else if (!playing && animation.playState === 'running') {
          const target = animation.effect?.target;
          if (target === sc || target?.matches?.('.sn-caption,.sn-picture,.sn-figure,.sn-concept-card,.sn-tile')) animation.finish();
          else animation.pause();
        }
      });
      sync();
    };
    let interaction = null;
    function show(next, run) {
      interaction?.close(); closeScenes();
      index = Math.max(0, Math.min(beats.length - 1, next)); elapsed = 0; last = null; ended = false;
      playing = !guided && !!run && !document.hidden;
      const beat = beats[index];
      caption.querySelector('.sn-kicker').textContent = beat.label || `Scene ${index + 1}`;
      caption.querySelector('h3').textContent = beat.title;
      caption.classList.toggle('sn-repeat-title', (beat.title || '').trim() === (page.title || '').trim());
      const copy = caption.querySelector('.sn-copy');
      copy.innerHTML = beat.html === undefined ? `<p>${esc(beat.caption)}</p>` : beat.html;
      caption.scrollTop = 0;
      window.ictlTypeset?.(copy);
      caption.classList.toggle('sn-long', beat.caption.length > 160);
      caption.classList.remove('sn-caption-in'); void caption.offsetWidth; caption.classList.add('sn-caption-in');
      kind = paint(picture, beat.visual || {}, kind, page);
      rail.querySelectorAll('button').forEach((button, i) => {
        button.classList.toggle('on', i === index); button.classList.toggle('seen', i < index);
        if (i === index) button.setAttribute('aria-current', 'step'); else button.removeAttribute('aria-current');
      });
      sc.dataset.scene = index;
      const currentButton = rail.children[index];
      rail.scrollLeft = Math.max(0, currentButton.offsetLeft - rail.offsetLeft - rail.clientWidth / 2);
      progress.firstElementChild.style.width = '0%'; progress.setAttribute('aria-valuenow', '0');
      sync();
      fitCaption();
      if (!playing && (!guided || reduced.matches)) animations().forEach(animation => animation.finish());
    }
    for (let i = 0; i < beats.length; i++) {
      const button = el('button', '', String(i + 1)); button.type = 'button';
      button.title = beats[i].title; button.setAttribute('aria-label', `Scene ${i + 1}: ${beats[i].title}`);
      button.onclick = () => show(i, false); rail.append(button);
    }
    const tick = now => {
      if (disposed) return;
      if (!sc.isConnected) { dispose(); return; }
      // playLesson writes its default instruction after rendering a page.
      if (firstFrame) { firstFrame = false; instruction(); }
      if (playing) {
        if (last !== null) elapsed += now - last;
        last = now;
        const pct = Math.min(100, elapsed / duration() * 100);
        progress.firstElementChild.style.width = pct + '%'; progress.setAttribute('aria-valuenow', String(Math.round(pct)));
        if (pct >= 100) {
          if (index < beats.length - 1) show(index + 1, true);
          else { ended = true; setPlaying(false); }
        }
      }
      frame = requestAnimationFrame(tick);
    };
    pause.onclick = () => { interaction?.close(); setPlaying(!playing); };
    replay.onclick = () => show(0, !guided && !reduced.matches);
    sc.addEventListener('keydown', event => {
      if (!guided && event.code === 'Space' && !event.target.closest('button, input, textarea')) { event.preventDefault(); if (!ended) setPlaying(!playing); }
    });
    interaction = window.ictlJssInteractions?.install({ root: sc, page, picture, controls: sc.querySelector('.sn-controls'), stop: () => setPlaying(false), getBeat: () => beats[index] });
    const visibility = () => { if (document.hidden) setPlaying(false); };
    const motion = () => { if (reduced.matches) setPlaying(false); sync(); };
    document.addEventListener('visibilitychange', visibility); reduced.addEventListener('change', motion);
    const observer = new MutationObserver(() => { if (!sc.isConnected) dispose(); });
    observer.observe(view, { childList: true });
    const resize = new ResizeObserver(fitCaption); resize.observe(caption.querySelector('.sn-copy'));
    function dispose() {
      if (disposed) return; disposed = true; cancelAnimationFrame(frame);
      observer.disconnect(); resize.disconnect(); picture._imageResize?.disconnect(); interaction?.dispose(); document.removeEventListener('visibilitychange', visibility); reduced.removeEventListener('change', motion);
      if (active?.root === sc) { active = null; document.body.classList.toggle('notes-focus', !!document.querySelector('.silent-notes,.pt-lesson,.model-lesson')); }
    }
    active = { root: sc, dispose };
    show(0, playing); frame = requestAnimationFrame(tick);
    return {
      advance() { if (index < beats.length - 1) { show(index + 1, false); return true; } return false; },
      back() { if (index > 0) { show(index - 1, false); return true; } return false; }
    };
  }
  window.ictlSilentRenderer={paint,render};
  const notes = kinds.npad;
  kinds.npad = (page, view, api) => {
    if (window.ictlJssNotes?.isJss()) {
      const story = window.ictlJssNotes.make(page);
      if (story.beats.length) return render(page, view, story);
    }
    return notes(page, view, api);
  };
})();
