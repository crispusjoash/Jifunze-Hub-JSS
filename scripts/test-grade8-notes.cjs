// Run using Electron with the local static server running. Audits every Grade 8 module.
const { app, BrowserWindow } = require('electron');
const fs = require('fs'), path = require('path');
const root = path.join(__dirname, '..');
const out = path.join(root, 'test_screenshots', 'grade8-notes'); fs.mkdirSync(out, { recursive: true });
const entries = [];
for (const folder of fs.readdirSync(path.join(root, 'content/grade8'), { withFileTypes: true })) {
  if (!folder.isDirectory() || folder.name.startsWith('_')) continue;
  for (const file of fs.readdirSync(path.join(root, 'content/grade8', folder.name))) if (/^\d+-\d+.*\.json$/.test(file)) entries.push({ folder: folder.name, file });
}
const report = { status: 'RUNNING', errors: [] };
const save = () => fs.writeFileSync(path.join(out, 'catalog-result.json'), JSON.stringify(report, null, 2)); save();
app.disableHardwareAcceleration();

async function audit(entries) {
  const require = (value, message) => { if (!value) throw Error(message); };
  const pause = ms => new Promise(resolve => setTimeout(resolve, ms));
  const readable = html => {
    const node = document.createElement('div'); node.innerHTML = html || '';
    node.querySelectorAll('li,p,div,tr,td,th,ul,ol,h3,h4').forEach(n => { n.prepend(document.createTextNode(' ')); n.append(document.createTextNode(' ')); });
    return node.textContent;
  };
  const words = value => (readable(value).normalize('NFC').toLocaleLowerCase().match(/[\p{L}\p{N}]+/gu) || []);
  const count = list => { const result = new Map(); list.forEach(w => result.set(w, (result.get(w) || 0) + 1)); return result; };
  const figuresOff = value => JSON.stringify(value, (key, v) => ['img', 'imgs'].includes(key) ? undefined : v);
  const results = { modules: 0, notesCards: 0, scenes: 0, watchPages: 0, revisionPages: 0, subjects: {}, changedWatchPages: 0, changedRevisionPages: 0, missingEvidence: 0, samples: [], removedExamples: [] };
  const subjects = ictl.SUBJECTS.filter(s => s.grade === 8);
  window.grade8Samples = {};
  window.grade8KnownCases = {};
  for (const entry of entries) {
    const subject = subjects.find(s => s.base.includes('/' + entry.folder + '/'));
    require(subject, 'Subject not registered: ' + entry.folder);
    const module = await (await fetch('../content/grade8/' + entry.folder + '/' + entry.file)).json();
    if (!module.topics) continue;
    results.modules++; ictl.setSubject(subject); ictl.ctx.mod = module;
    const before = JSON.stringify(module);
    for (const topic of module.topics) for (const item of topic.items) for (const page of item.pages || []) {
      if (page.type === 'npad') {
        results.notesCards++; results.subjects[entry.folder] = (results.subjects[entry.folder] || 0) + 1;
        const story = ictlGrade8Notes.make(page), rule = ictlGrade8Visuals.pages[ictlGrade8Notes.context(page).key];
        require(rule, 'Visual evidence key missing: ' + entry.folder + '/' + entry.file + ':' + page.title);
        require(story.beats.length, 'Empty notes card'); results.scenes += story.beats.length;
        require(story.beats.every(b => b.caption.trim()), 'Empty caption');
        if (!page.story) {
          const question = page.work ? page.steps[0].t.split('<p class="wk-go">')[0].replace(/<i>Question<\/i>/, '') : '';
          const original = page.work ? question + ' ' + page.work.steps.map(s => s.line + ' ' + (s.why || '')).join(' ') + ' ' + page.work.answer : page.steps.map(s => s.t).join(' ');
          const expected = count(words(original)), actual = count(words(story.beats.map(b => b.title + ' ' + b.caption).join(' ')));
          for (const [word, times] of expected) require((actual.get(word) || 0) >= times, 'Teaching text missing: ' + entry.folder + '/' + entry.file + ':' + page.title + ':' + word);
        }
        const illustrated = story.beats.some(b => b.visual.kind === 'gallery');
        if (!grade8Samples[entry.folder] || illustrated && !grade8Samples[entry.folder].illustrated) grade8Samples[entry.folder] = { subject, module, page, illustrated };
        if (entry.folder === 'agriculture-nutrition' && page.title.startsWith('Soil Erosion:')) grade8KnownCases.erosion = { subject, module, page };
        if (entry.folder === 'christian-religious-education' && page.title === 'The Origin of Sin') grade8KnownCases.eden = { subject, module, page };
      } else if (page.type === 'board') {
        results.watchPages++; const filtered = ictlGrade8Notes.filterBoard(page);
        require(filtered.beats.length > 0, 'An empty Watch and Learn page was produced');
        if (filtered !== page) results.changedWatchPages++;
        const writing = p => p.beats.filter(b => !b.photo).flatMap(b => b.ops.filter(o => o.o !== 'im' && !o.blend));
        require(JSON.stringify(writing(page)) === JSON.stringify(writing(filtered)), 'Watch and Learn teaching operations changed: ' + entry.file);
      } else if (page.type === 'revnotes') {
        results.revisionPages++; const filtered = ictlGrade8Notes.filterRevision(page);
        if (JSON.stringify(filtered) !== JSON.stringify(page)) results.changedRevisionPages++;
        const instruction = p => (p.sections || []).flatMap(s => s.b || []).filter(b => b.k !== 'fig');
        require(figuresOff(instruction(page)) === figuresOff(instruction(filtered)), 'Revision text changed: ' + entry.file);
      }
    }
    require(before === JSON.stringify(module), 'Source module was mutated: ' + entry.file);
  }
  for (const [name, sample] of Object.entries(grade8KnownCases)) {
    const bad = name === 'eden' ? 'x_apple' : 'ld_terrace';
    ictl.setSubject(sample.subject); ictl.ctx.mod = sample.module;
    const scene = ictlGrade8Notes.make(sample.page).beats[0];
    require(!(scene.visual.items || []).some(i => i.img === bad), name + ' still shows a mismatched image');
    results.removedExamples.push({ name, image: bad, caption: scene.caption });
  }
  require(!ictlGrade8Notes.allowed('ld_terrace', 'Grassed waterways and stone lines along the contour', { deny: [] }), 'Terraces confused with waterways or stone lines');
  require(ictlGrade8Notes.allowed('ld_terrace', 'Terraces are steps cut across a slope', { deny: [] }), 'Relevant terrace drawing was removed');
  require(ictlGrade8Notes.allowed('fb8_1_1_t2_0_0', 'Mark the integer in the worked example', { deny: [] }, { explicit: true }), 'An explicitly drawn example frame was removed');
  const misleading = { type: 'board', title: 'The Origin of Sin', beats: [{ photo: true, say: 'The passage mentions fruit, without naming a particular fruit.', clear: true, ops: [{ o: 'w', t: 'The passage mentions fruit', x: 60, y: 74 }, { o: 'im', src: 'x_apple', x: 700, y: 100, w: 200, h: 200 }, { o: 'w', t: 'Apple', x: 800, y: 338 }] }] };
  const checked = ictlGrade8Notes.filterBoard(misleading);
  require(!checked.beats[0].ops.some(op => op.src === 'x_apple' || op.t === 'Apple'), 'An image caption incorrectly approved its own unrelated image');
  require(checked.beats[0].ops.some(op => op.t === 'The passage mentions fruit'), 'Actual teaching text was removed with an image');
  for (const [folder, sample] of Object.entries(grade8Samples)) {
    ictl.setSubject(sample.subject); ictl.ctx.mod = sample.module;
    playLesson(sample.module, { pages: [sample.page] }, 'Grade 8 notes check', () => {});
    await pause(100);
    const node = document.querySelector('.silent-notes,.pt-lesson'); require(node, 'Player absent for ' + folder);
    if(sample.page.ptWalkthrough){require(node.querySelector('.pt-explanation').textContent.trim(),'Empty authored explanation');require(node.querySelector('svg'),'Missing authored diagram');results.samples.push({folder,page:sample.page.title,state:'guided'});continue;}
    if(node.classList.contains('topic-workspace')){require(node.querySelector('.tw-outline button'),'Explorer sections missing');require(node.querySelector('.sn-copy').textContent.trim(),'Empty explorer copy');results.samples.push({folder,page:sample.page.title,state:'explorer'});continue;}
    const beats = ictlGrade8Notes.make(sample.page).beats;
    const pick = Math.max(0, beats.findIndex(b => b.visual.kind === 'gallery'));
    node.querySelectorAll('.sn-scenes button')[pick].click();
    await pause(100);
    require(!document.querySelector('.mv-btn'), 'Old Play button on ' + folder);
    require(node.querySelector('.sn-copy').textContent.trim(), 'Empty rendered caption for ' + folder);
    const caption = node.querySelector('.sn-caption');
    require(caption.scrollHeight <= caption.clientHeight + 2, 'Representative caption overflow: ' + folder);
    for (const figure of node.querySelectorAll('.sn-figure')) {
      const media = figure.querySelector('.sn-media'), cap = figure.querySelector('figcaption');
      require(media.getBoundingClientRect().height + (cap ? cap.getBoundingClientRect().height + 8 : 0) <= figure.clientHeight + 2, 'Gallery image or label clipped: ' + folder);
    }
    results.samples.push({ folder, page: sample.page.title, beat: pick, state: node.dataset.state });
  }
  // A fixed 3/4 bar must never stand in for other fraction questions.
  const fractions = await (await fetch('../content/grade8/mathematics/1-2-fractions.json')).json();
  ictl.setSubject(ictl.SUBJECTS.find(s => s.id === 'math8')); ictl.ctx.mod = fractions;
  results.fractionPages = 0;
  for (const topic of fractions.topics) for (const item of topic.items) for (const page of item.pages || []) {
    const filtered = page.type === 'npad' ? ictlGrade8Notes.make(page) : page.type === 'board' ? ictlGrade8Notes.filterBoard(page) : page.type === 'revnotes' ? ictlGrade8Notes.filterRevision(page) : null;
    if (filtered) {
      require(!JSON.stringify(filtered).includes('g8c_fractionbar_724ecb70'), 'Blanket 3/4 diagram survived: ' + item.id + ':' + page.title);
      results.fractionPages++;
    }
  }
  const reciprocal = fractions.topics[0].items.find(i => i.id === 'nc').pages.find(p => p.title === 'Worked example 2 of 8');
  require(ictlGrade8Notes.make(reciprocal).beats.every(b => b.visual.diagram === 'fb8_1_2_t1_1_2'), 'The actual reciprocal-of-5 drawing was lost');
  window.fractionSample = { module: fractions, page: reciprocal };
  // All three JSS grades now use the silent movie player.
  for (const grade of [7, 8, 9]) {
    ictl.setSubject(ictl.SUBJECTS.find(s => s.base.includes('/grade'+grade+'/')));
    require(ictlJssNotes.isJss(), 'JSS grade disabled: ' + grade);
  }
  return results;
}

app.whenReady().then(async () => {
  const win = new BrowserWindow({ width: 1014, height: 653, useContentSize: true, show: false, webPreferences: { offscreen: true, backgroundThrottling: false } });
  const run = code => win.webContents.executeJavaScript(code);
  try {
    await win.loadURL('http://localhost:' + (process.env.PORT || 5173) + '/app/index.html?nocover=1');
    report.audit = await run(`(${audit.toString()})(${JSON.stringify(entries)})`); save();
    for (const folder of ['agriculture-nutrition', 'arabic', 'german', 'integrated-science', 'creative-arts-sports', 'mathematics']) {
      await run(`(()=>{const s=grade8Samples[${JSON.stringify(folder)}];ictl.setSubject(s.subject);ictl.ctx.mod=s.module;playLesson(s.module,{pages:[s.page]},'Grade 8 notes',()=>{});const beats=ictlGrade8Notes.make(s.page).beats;const pick=Math.max(0,beats.findIndex(b=>b.visual.kind==='gallery'));const scene=document.querySelectorAll('.sn-scenes button')[pick];if(scene)scene.click();if(!document.querySelector('.silent-notes,.pt-lesson,.model-lesson'))throw Error('Sample did not render');})()`);
      await new Promise(resolve => setTimeout(resolve, 1300));
      fs.writeFileSync(path.join(out, folder + '.png'), (await win.capturePage()).toPNG());
    }
    for (const section of ['nt', 'rv']) {
      await run(`(()=>{const s=grade8KnownCases.erosion;ictl.setSubject(s.subject);ictl.ctx.mod=s.module;const item=s.module.topics[0].items.find(i=>i.id===${JSON.stringify(section)});playLesson(s.module,{pages:[item.pages[0]]},'Grade 8 image review',()=>{});if(!document.querySelector('#view').children.length)throw Error('Native section did not render');})()`);
      await new Promise(resolve => setTimeout(resolve, 1300));
      fs.writeFileSync(path.join(out, 'checked-' + section + '.png'), (await win.capturePage()).toPNG());
    }
    for (const width of [1014, 720]) {
      await win.setContentSize(width, 653);
      await run(`(()=>{const s=fractionSample;ictl.setSubject(ictl.SUBJECTS.find(s=>s.id==='math8'));ictl.ctx.mod=s.module;playLesson(s.module,{pages:[s.page]},'Fraction image check',()=>{});})()`);
      await new Promise(resolve => setTimeout(resolve, 700));
      fs.writeFileSync(path.join(out, 'fraction-reciprocal-' + width + '.png'), (await win.capturePage()).toPNG());
    }
    report.status = 'PASS';
  } catch (error) { report.status = 'FAIL'; report.errors.push(error.stack || String(error)); }
  save(); console.log(JSON.stringify(report)); app.exit(report.errors.length ? 1 : 0);
}).catch(error => { report.status = 'FAIL'; report.errors.push(error.stack || String(error)); save(); app.exit(1); });
