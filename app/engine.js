// Jifunze Hub lesson engine v2: Fusion-style mind-map menus, animated scene lessons, owl quizzes, game and assessment sections.
// All content is JSON under /content; all art is generated from art.js. Fully offline.
const $ = (s) => document.querySelector(s);
const el = (t, c, h) => { const e = document.createElement(t); if (c) e.className = c; if (h != null) { e.innerHTML = h; if (window.ictlTypeset) window.ictlTypeset(e); } return e; };
const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const put = (p, n) => (p.append(n), n);
// Drawing numbers refer to worked examples, rather than a separate sequence.
window.ictlLessonTitle = title => String(title || '').replace(/^Drawing example (\d+)/, 'Drawing for worked example $1');
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const store = { get(k, d) { try { return JSON.parse(localStorage.getItem(k)) ?? d; } catch (_) { return d; } }, set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (_) {} } };
const SUBJECTS = [{ id: 'pts', title: 'Pre-Technical Studies', base: '../content/grade9/pre-technical/', avatar: 'zuri', badge: 'P' }, { id: 'math', title: 'Mathematics', base: '../content/grade9/mathematics/', avatar: 'amani', badge: 'M' }, { id: 'arts', title: 'Creative Arts and Sports', base: '../content/grade9/creative-arts/', avatar: 'baraka', badge: 'C' }, { id: 'sci', title: 'Integrated Science', base: '../content/grade9/integrated-science/', avatar: 'zuri', badge: 'I' }, { id: 'agri', title: 'Agriculture and Nutrition', base: '../content/grade9/agriculture-nutrition/', avatar: 'amani', badge: 'A' }, { id: 'ss', title: 'Social Studies', base: '../content/grade9/social-studies/', avatar: 'baraka', badge: 'S' }, { id: 'sw', title: 'Kiswahili', base: '../content/grade9/kiswahili/', avatar: 'zuri', badge: 'K' }, { id: 'en', title: 'English', base: '../content/grade9/english/', avatar: 'amani', badge: 'E' }, { id: 'cre', group: 're', title: 'Christian Religious Education (CRE)', base: '../content/grade9/christian-religious-education/', avatar: 'zuri', badge: 'R' }, { id: 'hre', group: 're', title: 'Hindu Religious Education (HRE)', base: '../content/grade9/hindu-religious-education/', avatar: 'amani', badge: 'H' }, { id: 'ire', group: 're', title: 'Islamic Religious Education (IRE)', base: '../content/grade9/islamic-religious-education/', avatar: 'baraka', badge: 'Q' }, { id: 'en7', grade: 7, title: 'English', base: '../content/grade7/english/', avatar: 'zuri', badge: 'E' }, { id: 'sw7', grade: 7, title: 'Kiswahili', base: '../content/grade7/kiswahili/', avatar: 'zuri', badge: 'K' }, { id: 'math8', grade: 8, title: 'Mathematics', base: '../content/grade8/mathematics/', avatar: 'amani', badge: 'M' }, { id: 'math7', grade: 7, title: 'Mathematics', base: '../content/grade7/mathematics/', avatar: 'amani', badge: 'M' }, { id: 'en8', grade: 8, title: 'English', base: '../content/grade8/english/', avatar: 'zuri', badge: 'E' }, { id: 'sw8', grade: 8, title: 'Kiswahili', base: '../content/grade8/kiswahili/', avatar: 'zuri', badge: 'K' }, { id: 'cre8', group: 're', grade: 8, title: 'Christian Religious Education (CRE)', base: '../content/grade8/christian-religious-education/', avatar: 'zuri', badge: 'R' }, { id: 'ire8', group: 're', grade: 8, title: 'Islamic Religious Education (IRE)', base: '../content/grade8/islamic-religious-education/', avatar: 'baraka', badge: 'Q' }, { id: 'cre7', group: 're', grade: 7, title: 'Christian Religious Education (CRE)', base: '../content/grade7/christian-religious-education/', avatar: 'zuri', badge: 'R' }, { id: 'ire7', group: 're', grade: 7, title: 'Islamic Religious Education (IRE)', base: '../content/grade7/islamic-religious-education/', avatar: 'baraka', badge: 'Q' }, { id: 'hre7', group: 're', grade: 7, title: 'Hindu Religious Education (HRE)', base: '../content/grade7/hindu-religious-education/', avatar: 'amani', badge: 'H' }, { id: 'hre8', group: 're', grade: 8, title: 'Hindu Religious Education (HRE)', base: '../content/grade8/hindu-religious-education/', avatar: 'amani', badge: 'H' }, { id: 'ss7', grade: 7, title: 'Social Studies', base: '../content/grade7/social-studies/', avatar: 'baraka', badge: 'S' }, { id: 'ss8', grade: 8, title: 'Social Studies', base: '../content/grade8/social-studies/', avatar: 'baraka', badge: 'S' }, { id: 'pts7', grade: 7, title: 'Pre-Technical Studies', base: '../content/grade7/pre-technical/', avatar: 'zuri', badge: 'P' }, { id: 'pts8', grade: 8, title: 'Pre-Technical Studies', base: '../content/grade8/pre-technical/', avatar: 'zuri', badge: 'P' }, { id: 'agri8', grade: 8, title: 'Agriculture and Nutrition', base: '../content/grade8/agriculture-nutrition/', avatar: 'amani', badge: 'A' }, { id: 'agri7', grade: 7, title: 'Agriculture and Nutrition', base: '../content/grade7/agriculture-nutrition/', avatar: 'amani', badge: 'A' }, { id: 'sci7', grade: 7, title: 'Integrated Science', base: '../content/grade7/integrated-science/', avatar: 'zuri', badge: 'I' }, { id: 'sci8', grade: 8, title: 'Integrated Science', base: '../content/grade8/integrated-science/', avatar: 'zuri', badge: 'I' }, { id: 'cas8', grade: 8, title: 'Creative Arts and Sports', base: '../content/grade8/creative-arts-sports/', avatar: 'baraka', badge: 'C' }, { id: 'cas7', grade: 7, title: 'Creative Arts and Sports', base: '../content/grade7/creative-arts-sports/', avatar: 'baraka', badge: 'C' }, { id: 'zh9', title: 'Mandarin', base: '../content/grade9/mandarin/', avatar: 'zuri', badge: '汉' }, { id: 'zh7', grade: 7, title: 'Mandarin', base: '../content/grade7/mandarin/', avatar: 'zuri', badge: '汉' }, { id: 'zh8', grade: 8, title: 'Mandarin', base: '../content/grade8/mandarin/', avatar: 'zuri', badge: '汉' },{ id: 'de9', title: 'German', base: '../content/grade9/german/', avatar: 'zuri', badge: 'D' }, { id: 'de7', grade: 7, title: 'German', base: '../content/grade7/german/', avatar: 'zuri', badge: 'D' }, { id: 'de8', grade: 8, title: 'German', base: '../content/grade8/german/', avatar: 'zuri', badge: 'D' }, { id: 'fr7', grade: 7, title: 'French', base: '../content/grade7/french/', avatar: 'amani', badge: 'F' }, { id: 'fr8', grade: 8, title: 'French', base: '../content/grade8/french/', avatar: 'amani', badge: 'F' }, { id: 'fr9', title: 'French', base: '../content/grade9/french/', avatar: 'amani', badge: 'F' }, { id: 'ar9', title: 'Arabic', base: '../content/grade9/arabic/', avatar: 'baraka', badge: 'ع' }, { id: 'ar7', grade: 7, title: 'Arabic', base: '../content/grade7/arabic/', avatar: 'baraka', badge: 'ع' }, { id: 'ar8', grade: 8, title: 'Arabic', base: '../content/grade8/arabic/', avatar: 'baraka', badge: 'ع' }];
let BASE = SUBJECTS[0].base;
const frame = $('#frame'), view = $('#view');
// Keep one uniform scale for drawings and pointer coordinates, but let the
// logical stage grow to consume the viewport instead of letterboxing it.
const fit = () => {
  const bounds = document.body.getBoundingClientRect();
  const width = bounds.width, height = bounds.height;
  if (!width || !height) return;
  const scale = Math.min(width / 1014, height / 653);
  frame.style.width = `${width / scale}px`;
  frame.style.height = `${height / scale}px`;
  frame.style.transform = `scale(${scale})`;
  frame.classList.remove('portrait-layout','mobile-layout','short-layout');
  const touch = matchMedia('(pointer:coarse)').matches || window.Capacitor?.getPlatform?.()==='android';
  frame.classList.toggle('touch-navigation',touch);
  frame.style.setProperty('--touch-target',(44/scale)+'px');
  frame.style.setProperty('--reading-scale',Math.max(1,0.75/scale));
  frame.style.setProperty('--activity-prompt-scale', Math.max(1, 1 / scale));
  frame.style.setProperty('--navigation-height',Math.max(70,touch?52/scale:70)+'px');
};
addEventListener('resize', fit);
if (window.visualViewport) window.visualViewport.addEventListener('resize', fit);
if (window.ResizeObserver) new ResizeObserver(fit).observe(document.body);
fit();

let navigationEpoch = 0;
const ctx = { map: null, strand: null, mod: null, subject: SUBJECTS[0], grade: 9 };
const ui = { onNext: null, onBack: null };
const progress = { get: () => store.get('progress', {}), mark(k, v) { const p = this.get(); p[k] = Object.assign(p[k] || {}, v); store.set('progress', p); } };
function setUI({ strip = '', back = false, next = false, banner = '', fill = 0 }) {
  $('#strip').textContent = strip; $('#back').disabled = !back; $('#next').disabled = !next; $('#fill').style.width = Math.round(fill * 100) + '%';
  const b = $('#banner'); b.dataset.text = banner; if (window.ictlStrip) window.ictlStrip(); else { b.textContent = banner; b.classList.toggle('on', !!banner); }   // engine25 docks the player and page text on this strip
}
$('#next').onclick = () => ui.onNext && ui.onNext(); $('#back').onclick = () => ui.onBack && ui.onBack();
$('#close').onclick = () => (window.__chessExit ? window.__chessExit() : (ctx.mod || ctx.strand) ? courseMenu() : gradeMenu());   // X: leave chess, or the current lesson/module (to the course menu), or a menu (to the main grades menu)
$('#t-menu').onclick = () => (ctx.mod ? moduleMap(ctx.mod) : courseMenu());
$('#t-font').onclick = () => frame.style.setProperty('--fs', frame.style.getPropertyValue('--fs') === '1.2' ? '1' : '1.2');
function overlay(html) { const o = $('#overlay'); if (!o.hidden) { o.hidden = true; return; } o.innerHTML = html; o.hidden = false; }
$('#t-help').onclick = () => overlay('<h2>How to use Jifunze Hub</h2><dl><dt>Next / Back arrows</dt><dd>Move through a lesson. Next unlocks when an activity is complete.</dd><dt>Menu button</dt><dd>Returns to the module map.</dd><dt>Book button</dt><dd>Opens the glossary.</dd><dt>A button</dt><dd>Makes the text bigger or smaller.</dd><dt>Quick questions, Game, Assessment</dt><dd>Practice and check what you learned.</dd></dl>');
$('#t-gloss').onclick = () => overlay('<h2>Glossary</h2><dl>' + ((ctx.mod && ctx.mod.glossary) || []).map((g) => `<dt>${esc(g.term)}</dt><dd>${esc(g.def)}</dd>`).join('') + '</dl>' + ((ctx.mod && ctx.mod.glossary) ? '' : '<p>Open a module to see its glossary.</p>'));
function reset(strip) { navigationEpoch++; view.innerHTML = ''; $('#overlay').hidden = true; ui.onNext = ui.onBack = null; setUI({ strip }); }

// ---------- mind-map helpers
function bez(p0, p1, p2, p3, t) { const u = 1 - t; return { x: u * u * u * p0[0] + 3 * u * u * t * p1[0] + 3 * u * t * t * p2[0] + t * t * t * p3[0], y: u * u * u * p0[1] + 3 * u * u * t * p1[1] + 3 * u * t * t * p2[1] + t * t * t * p3[1] }; }
function ribbon(p0, p1, p2, p3, w0, w1, fill) {
  const L = [], R = []; for (let i = 0; i <= 24; i++) { const t = i / 24, a = bez(p0, p1, p2, p3, t), b = bez(p0, p1, p2, p3, Math.min(1, t + 0.01)), dx = b.x - a.x, dy = b.y - a.y, n = Math.hypot(dx, dy) || 1, w = (w0 + (w1 - w0) * t) / 2;
    L.push([a.x - (dy / n) * w, a.y + (dx / n) * w]); R.push([a.x + (dy / n) * w, a.y - (dx / n) * w]); }
  return `<path d="M${L.map((p) => p.join(',')).join(' L')} L${R.reverse().map((p) => p.join(',')).join(' L')}Z" fill="${fill}"/>`;
}
const RIB = `<defs><linearGradient id="rg" x1="0" x2="1"><stop offset="0" stop-color="#e9ddf6"/><stop offset=".5" stop-color="#9c70cf"/><stop offset="1" stop-color="#5B2C8F"/></linearGradient></defs>`;

// long titles: shrink a label until it fits its box, and keep every node of a menu inside the page (bottom and top rows were cut off)
function fitMenu(m) {
  const fr = m.getBoundingClientRect(), k = (fr.width / m.clientWidth) || 1;
  const shrink = (e, ok, min) => { let f = parseFloat(getComputedStyle(e).fontSize) || 14; while (!ok() && f > min) { f -= 0.5; e.style.fontSize = f + 'px'; } };
  m.querySelectorAll('.leaf').forEach((d) => shrink(d, () => d.scrollHeight <= d.clientHeight + 1 && d.scrollWidth <= d.clientWidth + 1, 8));
  const mt = m.querySelector('.maptitle'); if (mt) shrink(mt, () => mt.scrollHeight <= 150, 11);
  const dense = [...m.querySelectorAll('.node.dense')], rowH = dense.length > 1 ? 410 / (Math.ceil(dense.length / 2) - 1) : 80;
  m.querySelectorAll('.node .pill').forEach((p) => shrink(p, () => p.getBoundingClientRect().height / k <= (p.closest('.dense') ? rowH - 3 : 74), p.closest('.dense') ? 9 : 11));
  m.querySelectorAll('.node').forEach((n) => {
    const r = n.getBoundingClientRect(); let dy = 0;
    if (r.bottom > fr.bottom - 4 * k) dy = (fr.bottom - 4 * k - r.bottom) / k; else if (r.top < fr.top + 2 * k) dy = (fr.top + 2 * k - r.top) / k;
    if (dy) n.style.top = (parseFloat(n.style.top) + dy) + 'px';
  });
}
function hubMenu({ strip, hubTitle, hubSub, nodes, foot }) {
  reset(strip); const m = el('div', 'map hub-menu' + (strip === 'Grades' ? ' grade-menu' : '')); const cx = 507, cy = 262, rx = 335, ry = 168, n = nodes.length; let rib = RIB;
  const dense = n > 8, rows = Math.ceil(n / 2);
  const pos = nodes.map((_, k) => {
    if (nodes[k].position) return nodes[k].position;
    if (dense) { const right = k < rows, i = right ? k : n - 1 - k, y = rows > 1 ? 32 + i * (410 / (rows - 1)) : cy; return [right ? cx + 317 : cx - 317, y]; }
    const th = ((-90 + (k + 0.5) * (360 / n)) * Math.PI) / 180; return [cx + rx * Math.cos(th), cy + ry * Math.sin(th)]; });
  pos.forEach(([x0, y]) => { const x = dense ? (x0 > cx ? x0 - 165 : x0 + 165) : x0; rib += ribbon([cx, cy], [cx + (x - cx) * 0.2, cy + (y - cy) * 0.9], [cx + (x - cx) * 0.7, cy + (y - cy) * 1.0], [x, y], 34, 6, 'url(#rg)'); });
  m.innerHTML = `<svg class="rib" viewBox="0 0 1014 507" width="1014" height="507">${rib}</svg>`;
  const hub = el('div', 'hub fadein', hubMonitor(esc(hubTitle), esc(hubSub || ''))); hub.style.left = cx + 'px'; hub.style.top = cy + 'px'; m.append(hub);
  nodes.forEach((nd, k) => {
    const d = el('div', 'node fadein' + (nd.locked ? ' locked' : ''), ''); d.style.left = pos[k][0] + 'px'; d.style.top = pos[k][1] + 'px'; d.style.animationDelay = k * 0.12 + 's';
    if (dense) { d.classList.add('dense'); d.innerHTML = `<div class="badge" style="left:-14px;top:-6px">${esc(nd.badge)}</div><div class="pill">${esc(nd.label)}<span class="tag">${esc(nd.tag || '')}</span></div>`; d.onclick = nd.onclick; m.append(d); return; }
    const low = pos[k][1] > cy + 80; const side = pos[k][0] < cx - 20 ? 'right:calc(100% - 6px)' : 'left:calc(100% - 6px)';
    d.innerHTML = `<div class="avatar" style="${low ? side + ';bottom:2px;left:auto;transform:none;' + (pos[k][0] < cx - 20 ? '' : 'right:auto;left:calc(100% - 6px);') : ''}">${person(nd.avatar || 'zuri', 'stand', low ? 84 : 96)}</div><div class="badge" style="left:-14px;top:-6px">${esc(nd.badge)}</div><div class="pill">${esc(nd.label)}</div><span class="tag">${esc(nd.tag || '')}</span>`;
    d.onclick = nd.onclick; m.append(d);
  });
  if (foot) put(m, el('div', 'ret', foot.text)).onclick = foot.onclick;
  m.ictlLayout = () => {
    const width=m.clientWidth,height=m.clientHeight,sx=width/1014,sy=height/507,centre=[cx*sx,cy*sy];
    hub.style.left=centre[0]+'px';hub.style.top=centre[1]+'px';let paths=RIB;
    [...m.querySelectorAll('.node')].forEach((node,index)=>{
      const low=pos[index][1]>cy+80,avatar=node.querySelector('.avatar');
      const half=node.offsetHeight/2,above=avatar?(low?Math.max(half,avatar.offsetHeight-half+2):half+avatar.offsetHeight-14):half;
      const x=pos[index][0]*sx,y=Math.max(above+3,Math.min(height-half-4,pos[index][1]*sy));
      node.style.left=x+'px';node.style.top=y+'px';const end=dense?x+(x>centre[0]?-165:165):x;
      paths+=ribbon(centre,[centre[0]+(end-centre[0])*.2,centre[1]+(y-centre[1])*.9],[centre[0]+(end-centre[0])*.7,y],[end,y],34,6,'url(#rg)');
    });
    const svg=m.querySelector('svg.rib');svg.setAttribute('viewBox',`0 0 ${width} ${height}`);svg.setAttribute('width',width);svg.setAttribute('height',height);svg.innerHTML=paths;
  };
  view.append(m);m.ictlLayout();fitMenu(m);
}

// ---------- screens
async function loadMap() { if(ctx.map)return ctx.map; const base=BASE; const map=await ictlLoadJSON(base+'curriculum-map.json'); if(BASE===base)ctx.map=map; return map; }
// English and Kiswahili are organised by theme (topic area), not by strand: the menus say Theme / Mada
const unitWord = () => (ctx.subject && ctx.subject.title === 'English' ? 'Theme' : ctx.subject && ctx.subject.title === 'Kiswahili' ? 'Mada' : 'Strand');
async function courseMenu() {
  const request=++navigationEpoch; const map = await loadMap(); if(request!==navigationEpoch)return; ctx.mod = null; ctx.strand = null; const prog = progress.get();
  const av = ['zuri', 'baraka', 'amani', 'owl', 'zuri'];
  hubMenu({ strip: 'Course Menu', hubTitle: ctx.subject.title, hubSub: 'Grade ' + (ctx.subject.grade || 9),
    nodes: map.strands.map((s, i) => { const ready = s.subStrands.some((x) => x.file); const total = s.subStrands.reduce((a, x) => a + x.lessons, 0);
      return { label: `${unitWord()} ${s.id}: ${s.title}`, badge: s.id, avatar: av[i % 5], tag: ready ? `${total} lessons` : `${total} lessons - coming soon`, locked: !ready, onclick: () => ready ? strandMenu(s) : toast('This ' + unitWord().toLowerCase() + ' is still being written.') }; }), foot: { text: 'Change subject', onclick: subjectMenu } });
}
function setSubject(sj) { ctx.subject = sj; ctx.grade = sj.grade || 9; BASE = sj.base; ctx.map = null; ctx.mod = null; ctx.strand = null; }
function gradeMenu() {
  ctx.mod = null; ctx.strand = null;
  hubMenu({ strip: 'Grades', hubTitle: 'Jifunze Hub', hubSub: 'Junior Secondary School: choose your grade', nodes: [7, 8, 9].map((g, i) => ({ position: [[217,178],[507,430],[797,178]][i], label: 'Grade ' + g, badge: String(g), avatar: ['zuri', 'baraka', 'amani'][i], tag: 'All subjects', onclick: () => { ctx.grade = g; subjectMenu(); } })) });
}
function subjectMenu() {
  ctx.mod = null; ctx.strand = null; const g = ctx.grade || 9; const top = SUBJECTS.filter((sj) => !sj.group && (sj.grade || 9) === g);
  const nodes = top.map((sj) => ({ label: sj.title, badge: sj.badge, avatar: sj.avatar, tag: 'Grade ' + g, onclick: () => { setSubject(sj); courseMenu(); } }));
  if (SUBJECTS.some((sj) => sj.group === 're' && (sj.grade || 9) === g)) nodes.push({ label: 'Religious Education', badge: 'R', avatar: 'zuri', tag: 'Grade ' + g + ': ' + SUBJECTS.filter((sj) => sj.group === 're' && (sj.grade || 9) === g).map((sj) => sj.title.split(' ')[0]).join(', '), onclick: reMenu });
  nodes.push({ label: 'Chess', badge: '♞', avatar: 'owl', tag: 'Play the computer or a friend', onclick: () => { window.__chessFrom = 'subjects'; window.openChess && window.openChess(); } });
  hubMenu({ strip: 'Subjects', hubTitle: 'Grade ' + g, hubSub: 'Choose a subject', nodes, foot: { text: 'Change grade', onclick: gradeMenu } });
}
function reMenu() {
  ctx.mod = null; ctx.strand = null;
  hubMenu({ strip: 'Religious Education', hubTitle: 'Religious Education', hubSub: 'Choose your religion', nodes: SUBJECTS.filter((sj) => sj.group === 're' && (sj.grade || 9) === (ctx.grade || 9)).map((sj) => ({ label: sj.title, badge: sj.badge, avatar: sj.avatar, tag: 'Grade ' + (ctx.grade || 9), onclick: () => { setSubject(sj); courseMenu(); } })), foot: { text: 'Back to subjects', onclick: subjectMenu } });
}
function toast(t) { const d = el('div', 'bubble', esc(t)); d.style.cssText = 'left:330px;top:210px;--tail:150px'; view.append(d); setTimeout(() => d.remove(), 1800); }
function strandMenu(s) {
  ctx.strand = s; ctx.mod = null; const av = ['baraka', 'zuri', 'amani'];
  hubMenu({ strip: `${unitWord()} ${s.id}: ${s.title}`, hubTitle: s.title, hubSub: 'Choose a module',
    nodes: s.subStrands.map((x, i) => ({ label: `${x.id} ${x.title}`, badge: x.id, avatar: av[i % 3], tag: x.file ? `${x.lessons} lessons` : 'coming soon', locked: !x.file, onclick: () => x.file ? openModule(x) : toast('This module is still being written.') })),
    foot: { text: 'Return to Course Menu', onclick: courseMenu } });
}
// The correct option is stored first in the lesson files, so options are shuffled each time a module opens: 'always pick the first one' must not score full marks.
function shuffleOptions(mod) { const mix = (qs) => (qs || []).forEach((q) => { const a = q.options; if (!Array.isArray(a)) return; for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } if (a.every((o) => /^[A-Z]$/.test(o.label || ''))) a.forEach((o, k) => { o.label = String.fromCharCode(65 + k); }); });
  const mixBank = (qs) => (qs || []).forEach((q) => { const a = q.bank; if (!Array.isArray(a)) return; for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } }); (mod.topics || []).forEach((t) => (t.items || []).forEach((it) => { if (it.type === 'quiz') mixBank(it.questions); })); mixBank(mod.assessment && mod.assessment.questions);
  (mod.topics || []).forEach((t) => (t.items || []).forEach((it) => { if (it.type === 'quiz') mix(it.questions); })); mix(mod.assessment && mod.assessment.questions); return mod; }
function addKcpePractice(mod, sub) {
  const scope = ctx.subject?.base?.match(/grade([4-9]\/[^/]+)\//)?.[1];
  const lessons = scope && window.ictlKcpeBank?.[scope + '/' + sub.file];
  if (!lessons) return mod;
  for (const topic of mod.topics || []) {
    const questions = lessons[topic.id];
    if (!questions?.length) continue;
    topic.items.push({
      id: 'kcpe-practice',
      type: 'quiz',
      title: 'Topic practice',
      intro: 'Practise what you learned in this topic.',
      questions: questions.map(q => ({ ...q, options: q.options.map(option => ({ ...option })) })),
    });
  }
  return mod;
}
async function openModule(sub) { const request=++navigationEpoch; const loaded=await ictlLoadJSON(BASE+sub.file); if(request!==navigationEpoch)return; ctx.mod=shuffleOptions(addKcpePractice(loaded, sub));ctx.mod.sub=sub;ctx.group=null;ctx.topic=null;moduleMap(ctx.mod); }

function moduleMap(mod) {
  // three levels of mind map: module -> (groups ->) topics -> the lessons of one topic; each level shows only one kind of branch so the page stays clear
  ctx.mod = mod; reset(`${mod.title} | Mindmap`); const prog = progress.get(); const m = el('div', 'map');
  const grp = mod.groups && mod.groups.length ? mod.groups.find((q) => q.id === ctx.group) : null, lvl1 = !!(mod.groups && mod.groups.length && !grp), tp = ctx.topic ? mod.topics.find((q) => q.id === ctx.topic) : null;
  const doneOf = (t) => t.items.filter((it) => (progressEntry(mod, itemSuffix(t,it),prog) || {}).done).length;
  let all;
  if (tp) all = tp.items.map((it) => ({ title: it.title, single: true, item: it, topic: tp }));
  else if (lvl1) all = mod.groups.map((g) => ({ title: g.title, single: true, group: g }));
  else all = (grp ? mod.topics.filter((t) => grp.topics.includes(t.id)) : mod.topics).map((t) => ({ title: t.title, single: true, tnode: t }));
  if (!tp && !grp) all = all.concat([{ title: 'Module game', single: true, game: mod.game }, { title: 'Module assessment', single: true, assess: mod.assessment }]);
  const rows = all.length, avail = 507 - 34 - 16; let gap = 14, rowH = Math.min(44, Math.floor((avail - (rows - 1) * gap) / rows));
  if (rowH < 20) { gap = 8; rowH = Math.min(44, Math.floor((avail - (rows - 1) * gap) / rows)); }
  const total = rows * rowH + (rows - 1) * gap; let y = (507 - 34 - total) / 2; const O = [286, 262]; let rib = RIB, html = '';
  all.forEach((x) => {
    const top = y, yc = top + rowH / 2, endx = 596, st = `top:${top}px;height:${rowH}px`, two = `display:flex;align-items:center;line-height:1.15;${st}`;
    rib += ribbon(O, [O[0] + 140, O[1]], [470, yc], [endx, yc], 22, 3, 'url(#rg)') + `<circle cx="${endx}" cy="${yc}" r="5" fill="#5B2C8F"/>`;
    if (x.item) { const done = (progressEntry(mod,itemSuffix(x.topic,x.item),prog) || {}).done; html += `<div class="leaf fadein ${done ? 'done' : ''}" style="${two};font-weight:700;color:#111;font-size:15px" data-i="${esc(x.topic.id + '/' + x.item.id)}"><span class="ico">${{ lesson: '▶', quiz: '?', game: '★' }[x.item.type] || '▶'}</span>${esc(x.title)}</div>`; }
    else if (x.tnode) { const n = x.tnode.items.length, d = doneOf(x.tnode); html += `<div class="leaf fadein ${d === n ? 'done' : ''}" title="${esc(x.title)}" style="${two};font-weight:700;color:#111;font-size:${rowH >= 36 ? 14 : 13}px" data-tn="${esc(x.tnode.id)}"><span class="ico">▶</span><span style="display:block;min-width:0">${esc(x.title)} <span style="font-weight:400;color:#666;font-size:12px">· ${d} of ${n} done</span></span></div>`; }
    else if (x.group) { const ts = mod.topics.filter((t) => x.group.topics.includes(t.id)), nd = ts.reduce((a, t) => a + doneOf(t), 0), ni = ts.reduce((a, t) => a + t.items.length, 0);
      html += `<div class="leaf fadein ${nd === ni ? 'done' : ''}" style="${two};font-weight:700;color:#111;font-size:15px" data-g="${esc(x.group.id)}"><span class="ico">▶</span>${esc(x.title)} <span style="font-weight:400;color:#666;font-size:12.5px">&nbsp;· ${ts.length} topics, ${nd} of ${ni} done</span></div>`; }
    else { const type = x.game ? 'game' : 'assessment', done = (progressEntry(mod,type,prog) || {}).done; html += `<div class="leaf fadein ${done ? 'done' : ''}" style="${two};font-weight:700;color:#111;font-size:15px" data-i="${type}"><span class="ico">${x.game ? '★' : '✎'}</span>${esc(x.title)}</div>`; }
    y += rowH + gap;
  });
  m.innerHTML = `<svg class="rib" viewBox="0 0 1014 507" width="1014" height="507">${rib}</svg>${html}`;
  const ch = el('div', 'mapchar fadein', person(mod.hero || 'baraka', 'stand', 250)); m.append(ch); put(m, el('div', 'badge', mod.sub.id)).style.cssText = 'left:98px;top:312px;width:56px;height:44px;border-radius:22px;font-size:20px;line-height:44px';
  m.append(el('div', 'maptitle', esc(tp ? tp.title : grp ? grp.title : mod.title)));
  const back = tp ? () => { ctx.topic = null; moduleMap(mod); } : grp ? () => { ctx.group = null; moduleMap(mod); } : () => strandMenu(ctx.strand || ctx.map.strands.find((s) => s.subStrands.some((q) => q.id === mod.sub.id)));
  const ret = el('div', 'ret', tp ? 'Back to ' + (grp ? grp.title : mod.title) : grp ? 'Back to ' + mod.title : 'Return to ' + unitWord() + ' Menu'); ret.onclick = back; m.append(ret);
  m.querySelectorAll('.leaf').forEach((d) => d.onclick = () => {
    if (d.dataset.g) { ctx.group = d.dataset.g; return moduleMap(mod); }
    if (d.dataset.tn) { ctx.topic = d.dataset.tn; return moduleMap(mod); }
    const i = d.dataset.i; const found = i === 'game' ? { item: { ...mod.game, type: 'game', title: 'Module game' } } : i === 'assessment' ? { item: { ...mod.assessment, type: 'assessment', title: 'Module assessment' } } : (() => { const [tid, iid] = i.split('/'), t = mod.topics.find((q) => q.id === tid); return { item: t.items.find((q) => q.id === iid), topic: t }; })(); runItem(mod, found.topic, found.item); });   // item ids (n1, rv ...) repeat in every topic, so look up inside the clicked topic
  view.append(m); fitMenu(m); setUI({ strip: `${mod.title} | Mindmap`, banner: '' });
}

const itemSuffix=(topic,it)=>(topic?topic.id+'/':'')+it.id;
const progressIdentity=mod=>{
  const scope=(ctx.subject?.base||'').match(/grade[789]\/[^/]+/)?.[0];
  if(!scope)throw Error('A grade and subject are required to save lesson progress');
  return scope+':'+(mod.sub?.id||mod.id);
};
const progressKey=(mod,suffix)=>'v2:'+progressIdentity(mod)+':'+suffix;
function progressEntry(mod,suffix,records=progress.get()){
  const scoped=records[progressKey(mod,suffix)];if(scoped!==undefined)return scoped;
  const owners=window.ictlJssVisuals?.progressScopes?.[mod.id];
  // Never copy a shared old record into unrelated subjects. Keep old records
  // intact and recognise them only where the authored catalogue is unambiguous.
  return owners?.length===1&&owners[0]===progressIdentity(mod)?records[mod.id+':'+suffix]:undefined;
}
const itemKey = (mod, topic, it) => progressKey(mod,itemSuffix(topic,it));
function runItem(mod, topic, item) {
  const key = item.type === 'game' || item.type === 'assessment' ? progressKey(mod,item.type) : itemKey(mod, topic, item);
  const strip = [mod.title, topic && topic.title, item.title].filter(Boolean).join(' | ');
  const finish = (res) => { progress.mark(key, Object.assign({ done: true }, res || {})); moduleMap(mod); };
  ({ lesson: playLesson, quiz: playQuiz, game: playGame, assessment: playAssessment })[item.type](mod, item, strip, finish);
}

// ---------- lesson player
const kinds = {};
function playLesson(mod, item, strip, done) {
  const pages = item.pages; let i = 0, gate = false, adv = null, bk = null, ok = 0, tried = 0;
  const api = { index: 0, unlock() { gate = false; setUI({ strip, back: i > 0, next: true, banner: 'Click on Next to continue.', fill: (i + 1) / pages.length }); }, record(g) { tried++; if (g) ok++; } };
  function show() {
    reset(strip); api.index = i; const r = kinds[pages[i].type](pages[i], view, api) || {}; gate = !!r.gate; adv = r.advance || null; bk = r.back || null;
    setUI({ strip, back: i > 0 || !!bk, next: !gate, banner: gate ? '' : 'Click on Next to continue.', fill: (i + 1) / pages.length });
    ui.onNext = () => { if (adv && adv()) return; if (gate) return; if (i < pages.length - 1) { i++; show(); } else done({ score: tried ? Math.round((100 * ok) / tried) : null }); };
    ui.onBack = () => { if (bk && bk()) return; if (i > 0) { i--; show(); } };   // pages with their own steps (the notes kit) step back inside the page first
    if (item.draft) view.append(el('span', 'draft', 'DRAFT'));
  }
  show();
}
// Bright designed stages (bg: 'bright-0'..'bright-7'): clean coloured canvas with sweeping ribbons and gently floating shapes, no photographs.
const BRIGHT = [['#FFF4DE', '#FFFFFF', '#6B3FA0', '#E8A42B'], ['#EDE3FA', '#FFFFFF', '#8E5CC7', '#2f5fc0'], ['#DDF3F1', '#FFFFFF', '#0f8b8d', '#E8A42B'], ['#FFE6D2', '#FFFFFF', '#F26B3A', '#6B3FA0'],
  ['#DCE9FF', '#FFFFFF', '#2f5fc0', '#8E5CC7'], ['#DFF4E4', '#FFFFFF', '#2e9e5b', '#E8A42B'], ['#FFF0B0', '#FFFFFF', '#E8A42B', '#6B3FA0'], ['#2A1650', '#4B2A86', '#E8A42B', '#8E5CC7']];
function brightScene(n) {
  const [c1, c2, a, b] = BRIGHT[n % 8], r = (i) => { const x = Math.sin((n + 1) * 91.7 + i * 12.9898) * 43758.5453; return x - Math.floor(x); }, flip = n % 2 ? -1 : 1, dark = n % 8 === 7;
  const rib = (op1, op2) => flip > 0 ? `<path d="M-60,470 C220,330 430,540 660,360 S960,120 1100,170 V-20 H-60 Z" fill="${a}" opacity="${op1}"/><path d="M-60,520 C250,420 470,560 720,430 S980,260 1100,300 V560 H-60 Z" fill="${b}" opacity="${op2}"/>` : `<path d="M1080,470 C800,330 590,540 360,360 S60,120 -80,170 V-20 H1080 Z" fill="${a}" opacity="${op1}"/><path d="M1080,520 C770,420 550,560 300,430 S40,260 -80,300 V560 H1080 Z" fill="${b}" opacity="${op2}"/>`;
  let sh = ''; for (let i = 0; i < 9; i++) {
    const x = 40 + r(i) * 930, y = 30 + r(i + 20) * 440, k = i % 3, d = 7 + r(i + 40) * 16, col = i % 2 ? a : b, dur = 5 + r(i + 60) * 6, op = dark ? .45 : .32;
    const shape = k === 0 ? `<circle cx="${x}" cy="${y}" r="${d}" fill="${col}"/>` : k === 1 ? `<circle cx="${x}" cy="${y}" r="${d}" fill="none" stroke="${col}" stroke-width="4"/>` : `<rect x="${x - d}" y="${y - d}" width="${d * 1.8}" height="${d * 1.8}" rx="4" fill="${col}" transform="rotate(${r(i + 80) * 60} ${x} ${y})"/>`;
    sh += `<g opacity="${op}" style="animation:bfloat ${dur}s ease-in-out ${-r(i) * 5}s infinite alternate">${shape}</g>`; }
  return `<svg class="scene-img bright" viewBox="0 0 1014 507" preserveAspectRatio="xMidYMid slice"><defs><linearGradient id="bg${n}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${c1}"/><stop offset="1" stop-color="${c2}"/></linearGradient></defs><rect width="1014" height="507" fill="url(#bg${n})"/>${rib(dark ? .55 : .22, dark ? .4 : .16)}<g opacity="${dark ? .12 : .06}" stroke="${dark ? '#fff' : '#24113D'}" stroke-width="1">${Array.from({ length: 12 }, (_, i) => `<path d="M${i * 90},0 V507"/>`).join('')}</g>${sh}</svg>`;
}
function stage(p) {
  if (/^bright-\d+$/.test(p.bg || '')) { const s = el('div', 'scene bright-scene'); s.innerHTML = brightScene(+p.bg.slice(7)) + (p.props || []).filter((o) => o.img).map((o) => `<img class="propimg" src="${ART.prop(o.img)}" style="left:${o.x}px;bottom:${o.y}px;height:${o.h}px" draggable="false">`).join(''); return s; }
  const FALLBACK = { 'talent-show': 'school', 'career-fair': 'school', 'store-room': 'workshop' }; const s = el('div', 'scene'), url = ART.scene(p.bg || 'workshop') || ART.scene(FALLBACK[p.bg] || 'workshop');
  if (url) s.innerHTML = `<img class="scene-img" src="${url}" style="object-position:center ${(p.posY ?? 0.72) * 100}%" draggable="false">` + (p.props || []).filter((o) => o.img).map((o) => `<img class="propimg" src="${ART.prop(o.img)}" style="left:${o.x}px;bottom:${o.y}px;height:${o.h}px" draggable="false">`).join('');
  else s.innerHTML = sceneSVG(p.bg || 'workshop', (p.props || []).filter((o) => o.k).map((o) => PROPS[o.k](...o.a)).join(''));
  if (/^ph-/.test(p.bg || '') && ART.credit(p.bg)) s.append(el('div', 'phcredit', esc(ART.credit(p.bg))));
  return s;
}
function actor(sc, who, x, pose, h = 230, bottom) { if (ART.has(who)) h = Math.round(h * 1.25); const a = el('div', 'actor' + (x > 500 ? ' right' : ''), person(who, pose, h)); a.style.left = x + 'px'; if (bottom != null) a.style.bottom = bottom + 'px'; a.dataset.h = h; a.dataset.who = who; sc.append(a); return a; }
const setPose = (a, pose) => { a.innerHTML = person(a.dataset.who, pose, +a.dataset.h); };

kinds.scene = (p, v) => {
  const sc = stage(p); v.append(sc); const act = {}; (p.chars || []).forEach((c) => { act[c.who] = actor(sc, c.who, c.x, c.pose, c.h || 230, c.bottom); }); let li = -1, bub = null;
  const line = () => { li++; const L = p.lines[li]; bub && bub.remove(); Object.values(act).forEach((a) => a.classList.remove('talking')); if (L.poses) Object.entries(L.poses).forEach(([w, ps]) => act[w] && setPose(act[w], ps));
    const a = act[L.who]; if (a) a.classList.add('talking'); bub = el('div', 'bubble', L.text); const ax = a ? a.offsetLeft : 400, left = Math.max(12, Math.min(1014 - 370, ax - 60));
    bub.style.left = left + 'px'; bub.style.bottom = (56 + (a ? +a.dataset.h : 230) + 20) + 'px'; bub.style.setProperty('--tail', Math.max(20, Math.min(300, ax + 40 - left)) + 'px'); sc.append(bub); };
  line(); sc.append(el('div', 'nexttag', 'NEXT')); return { advance: () => { if (li < p.lines.length - 1) { line(); return true; } return false; } };
};
kinds.notes = (p, v) => {
  const sc = stage(p); v.append(sc); actor(sc, p.char || 'zuri', 700, p.pose || 'wave', 260);
  sc.append(el('div', 'card', `<div class="head"><i></i><i></i><i></i></div><div class="body"><h3>${esc(p.title)}</h3><ul>${p.bullets.map((b, k) => `<li style="animation-delay:${0.3 + k * 0.55}s">${b}</li>`).join('')}</ul></div>`));
};
function activity(p, v, title, hint) { const sc = stage(p); v.append(sc); const a = actor(sc, p.char || 'zuri', 800, 'stand', 240); const pn = el('div', 'panel', `<h2>${esc(title)}</h2><p class="activity-prompt">${esc(hint)}</p>`); sc.append(pn); return { sc, a, pn }; }
const cheer = (a) => { setPose(a, 'wave'); a.classList.add('react'); };
kinds.cards = (p, v, api) => { const { a, pn } = activity(p, v, p.title, 'Tap each card to flip it over.'); const g = el('div', 'grid'); let seen = 0;
  p.cards.forEach((c) => { const f = el('div', 'flip', `<div class="in"><div class="face f">${c.front}</div><div class="face b">${c.back}</div></div>`); let once = false; f.onclick = () => { f.classList.toggle('on'); if (!once) { once = true; if (++seen === p.cards.length) { cheer(a); api.unlock(); } } }; g.append(f); }); pn.append(g); return { gate: true }; };
kinds.match = (p, v, api) => { const { a, pn } = activity(p, v, p.prompt, 'Click an item on the left, then its partner on the right.'); const L = el('div'), R = el('div'); let pick = null, left = p.pairs.length, miss = 0;
  p.pairs.forEach((pr, i) => { const c = el('div', 'chip', pr[0]); c.onclick = () => { if (c.classList.contains('done')) return; L.querySelectorAll('.chip').forEach((x) => x.classList.remove('sel')); c.classList.add('sel'); pick = { i, c }; }; L.append(c); });
  [...p.pairs.keys()].sort(() => Math.random() - 0.5).forEach((i) => { const c = el('div', 'chip', p.pairs[i][1]); c.onclick = () => { if (!pick || c.classList.contains('done')) return;
    if (pick.i === i) { c.classList.add('done'); pick.c.classList.remove('sel'); pick.c.classList.add('done'); pick = null; if (--left === 0) { api.record(miss === 0); cheer(a); api.unlock(); } } else { miss++; c.classList.add('shake'); setTimeout(() => c.classList.remove('shake'), 350); } }; R.append(c); });
  const cols = el('div', 'cols'); cols.append(L, R); pn.append(cols); return { gate: true }; };
kinds.order = (p, v, api) => { const { a, pn } = activity(p, v, p.prompt, 'Click the steps in the correct order.'); const list = el('div'), got = el('ol'); let next = 0, miss = 0;
  [...p.items.keys()].sort(() => Math.random() - 0.5).forEach((i) => { const c = el('div', 'chip', p.items[i]); c.onclick = () => { if (c.classList.contains('done')) return;
    if (p.items[i] === p.items[next]) { c.classList.add('done'); got.append(el('li', '', p.items[i])); if (++next === p.items.length) { api.record(miss === 0); cheer(a); api.unlock(); } } else { miss++; c.classList.add('shake'); setTimeout(() => c.classList.remove('shake'), 350); } }; list.append(c); });
  pn.append(list, el('b', '', 'Your order:'), got); return { gate: true }; };
kinds.hotspot = (p, v, api) => {
  // The picture sits below a strip (BAR px) that holds the prompt, the counter and the names of the hazards found,
  // so nothing but thin rings is ever drawn over the picture itself.
  const BAR = 98, sc = stage(p); v.append(sc); let found = 0; const N = p.hazards.length;
  const img = sc.querySelector('.scene-img'); if (img) img.style.cssText = `top:${BAR}px;height:calc(100% - ${BAR}px);object-position:center ${(p.posY ?? 0.72) * 100}%`;
  const bar = el('div', 'hotbar', `<div class="hbtop"><span class="hbprompt">${esc(p.prompt)}</span><span class="hotcount2">Found 0 / ${N}</span></div><div class="hbchips"></div>`); sc.append(bar);
  const cnt = bar.querySelector('.hotcount2'), chips = bar.querySelector('.hbchips');
  // hazards: normalised image coordinates (nx, ny, nr), mapped like object-fit:cover into the area below the strip
  const posY = p.posY ?? 0.72, AH = 507 - BAR, cover = (h) => { if (h.nx == null) { const t = su(h.x, h.y); return { x: t.x, y: t.y, r: h.r * 1.27 }; }
    const k = Math.max(1014 / 1672, AH / 941), dw = 1672 * k, dh = 941 * k; return { x: (1014 - dw) / 2 + h.nx * dw, y: BAR + (AH - dh) * posY + h.ny * dh, r: h.nr * dw }; };
  p.hazards.forEach((h) => { const q = cover(h), r = q.r, d = el('div', 'hot'); d.style.cssText = `left:${q.x}px;top:${q.y}px;width:${r * 2}px;height:${r * 2}px`; d.title = '';
    d.onclick = (e) => { e.stopPropagation(); if (d.classList.contains('found')) return; d.classList.add('found'); chips.append(el('span', 'hchip', '✓ ' + esc(h.label))); cnt.textContent = `Found ${++found} / ${N}`; sfx.play('ok'); api.record(true);
      if (found === N) { cnt.classList.add('done'); api.unlock(); } }; sc.append(d); });
  sc.onclick = (e) => { if (e.target.closest('.hot') || found === N) return; const r = sc.getBoundingClientRect(), k = r.width / 1014; const m = el('div', 'hot miss'); m.style.cssText = `left:${(e.clientX - r.left) / k}px;top:${(e.clientY - r.top) / k}px;width:40px;height:40px;pointer-events:none`; sc.append(m); setTimeout(() => m.remove(), 400); };
  return { gate: true };
};

// ---------- quiz (separate "Quick questions" section) with owl
const isMulti = (q) => q.options.filter((o) => o.correct).length > 1;
function playQuiz(mod, item, strip, done) {
  const qs = item.questions; let i = -1, submitted = false; const res = [];
  const owlSay = (box, t) => { box.querySelector('.bubble')?.remove(); if (t) box.append(el('div', 'bubble', t)); };
  function intro() { reset(strip); const q = el('div', 'quiz'); q.innerHTML = `<div class="qcard"><b>Before you start...</b>${esc(item.intro || 'Try the questions that follow. Good luck!')}<br><br>There are ${qs.length} questions.</div><div class="owlbox">${owl(170)}</div>`; view.append(q); setUI({ strip, next: true, banner: 'Click on Next to continue.' }); ui.onNext = () => { i = 0; question(); }; }
  function question() {
    reset(strip); submitted = false; const q = qs[i]; const multi = isMulti(q); const root = el('div', 'quiz'); const box = el('div', 'owlbox', owl(170));
    root.innerHTML = `<div class="qcard"><b>Question ${i + 1}</b>${esc(q.q)}<br>${multi ? 'Click on <b style="display:inline;border:0">all</b> the statements you think are correct. Then click on <b style="display:inline;border:0">Submit</b>.' : 'Choose the best answer, then click on <b style="display:inline;border:0">Submit</b>.'}</div>`;
    const wrap = el('div', 'opts'); const opts = q.options.map((o, k) => { const d = el('div', 'opt', `<span class="n">${k + 1}</span><span>${o.text}</span>`); d.onclick = () => { if (submitted) return; if (multi) d.classList.toggle('sel'); else { opts.forEach((x) => x.classList.remove('sel')); d.classList.add('sel'); } sb.disabled = !opts.some((x) => x.classList.contains('sel')); }; wrap.append(d); return d; });
    const sbw = el('div', 'submit'), sb = el('button', '', 'SUBMIT'); sb.disabled = true; sbw.append(sb);
    sb.onclick = () => { submitted = true; sb.disabled = true; const ok = q.options.every((o, k) => !!o.correct === opts[k].classList.contains('sel')); res.push({ ok, topic: q.topic });
      opts.forEach((d, k) => { if (q.options[k].correct) d.classList.add('right'); else if (d.classList.contains('sel')) d.classList.add('wrong'); });
      owlSay(box, ok ? (q.right || 'Well done!') : (q.wrong || "That's not right. We'll tell you which topics you may need to look at again when you've finished the questions.")); setUI({ strip, back: false, next: true, banner: 'Click on Next to move on.', fill: (i + 1) / qs.length }); };
    root.append(wrap, sbw, box); view.append(root); setUI({ strip, next: false, fill: i / qs.length });
    ui.onNext = () => { if (!submitted) return; if (++i < qs.length) question(); else results(); };
  }
  function results() {
    reset(strip); const score = res.filter((r) => r.ok).length, pct = Math.round((100 * score) / qs.length); const weak = [...new Set(res.filter((r) => !r.ok).map((r) => r.topic).filter(Boolean))];
    const r = el('div', 'result', `<h2>Quick questions: results</h2><div class="big">${score} / ${qs.length}</div><p>${pct >= 70 ? 'Great work!' : pct >= 40 ? 'Good try. A little more practice will help.' : 'Keep going. Review the lesson and try again.'}</p>${weak.length ? `<h3>Topics to look at again</h3><ul>${weak.map((t) => `<li>${esc(t)}</li>`).join('')}</ul>` : '<p><b>You answered every question correctly.</b></p>'}`);
    view.append(r); setUI({ strip, next: true, banner: 'Click on Next to return to the module map.', fill: 1 }); ui.onNext = () => done({ score: pct });
  }
  intro();
}

// ---------- game: help the climber reach the top (hangman mechanics)
function playGame(mod, item, strip, done) {
  const rounds = item.rounds; let r = 0, score = 0; const LETTERS = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ';
  function round() {
    reset(strip); const q = rounds[r], ans = q.answer.toUpperCase(); let lives = 6; const got = new Set(); let over = false;
    const sc = stage({ bg: 'sitesvg', props: [{ k: 'ladder', a: [210, 70, 330, 0, 60, 9] }] }); view.append(sc);
    const c = el('div', 'climber', person('baraka', 'climb', 150)); c.style.left = '368px'; c.style.bottom = (60 + r * 70) + 'px'; sc.append(c);
    const top = el('div', 'hm-top', `<div class="hm-clue">Q${r + 1}. ${esc(q.clue)}</div><div class="hm-word"></div><div class="lives"></div>`); const fb = el('div', 'gamefb'); const keys = el('div', 'keys');
    const draw = () => { top.querySelector('.hm-word').textContent = [...ans].map((ch) => (ch === ' ' ? '  ' : got.has(ch) || !/[A-Z]/.test(ch) ? ch : '_')).join(' '); top.querySelector('.lives').textContent = '❤'.repeat(lives) + '♡'.repeat(6 - lives); };
    LETTERS.split('').forEach((ch) => { const k = el('button', 'key', ch); k.onclick = () => { if (over || k.classList.contains('used')) return; k.classList.add('used'); if (ans.includes(ch)) { got.add(ch); k.classList.add('hit'); } else { lives--; c.classList.remove('shakeme'); void c.offsetWidth; c.classList.add('shakeme'); } draw();
      const won = [...ans].every((x) => !/[A-Z]/.test(x) || got.has(x)); if (won || lives === 0) { over = true; if (won) { score++; c.style.bottom = (60 + (r + 1) * 70) + 'px'; } else c.style.bottom = '60px';
        fb.innerHTML = `<div class="bubble">${won ? 'Wow! You got it right.' : 'Oh no! The answer was ' + ans + '.'}</div>`; const n = el('button', '', r + 1 < rounds.length ? 'Next question' : 'Finish'); n.onclick = () => { if (++r < rounds.length) round(); else end(); }; fb.append(n); } }; keys.append(k); });
    sc.append(top, fb, keys); draw(); setUI({ strip, next: false, fill: r / rounds.length });
  }
  function end() { reset(strip); const pct = Math.round((100 * score) / rounds.length); const rs = el('div', 'result', `<h2>Game over</h2><div class="big">${score} / ${rounds.length}</div><p>${score === rounds.length ? 'You climbed all the way to the top!' : 'Good effort. Play again to climb higher.'}</p>`); view.append(rs); setUI({ strip, next: true, banner: 'Click on Next to return to the module map.', fill: 1 }); ui.onNext = () => done({ score: pct }); }
  round();
}

// ---------- module assessment: no feedback until the end, then competency level per outcome
function playAssessment(mod, item, strip, done) {
  const qs = item.questions, lv = item.levels || [[80, 'Exceeding Expectation'], [60, 'Meeting Expectation'], [40, 'Approaching Expectation'], [0, 'Below Expectation']]; let i = -1, sel = false; const res = [];
  function intro() { reset(strip); const q = el('div', 'quiz'); q.innerHTML = `<div class="qcard"><b>Module assessment</b>${esc(item.intro || 'Answer all the questions. You will see your results at the end.')}<br><br>There are ${qs.length} questions.</div><div class="owlbox">${owl(170)}</div>`; view.append(q); setUI({ strip, next: true, banner: 'Click on Next to begin.' }); ui.onNext = () => { i = 0; question(); }; }
  function question() {
    reset(strip); sel = false; const q = qs[i], multi = isMulti(q), root = el('div', 'quiz'); root.innerHTML = `<div class="qcard"><b>Question ${i + 1} of ${qs.length}</b>${esc(q.q)}<br>${multi ? 'Select <b style="display:inline;border:0">all</b> correct answers.' : 'Choose one answer.'}</div>`;
    const wrap = el('div', 'opts'); const opts = q.options.map((o, k) => { const d = el('div', 'opt', `<span class="n">${k + 1}</span><span>${o.text}</span>`); d.onclick = () => { if (sel === 'done') return; if (multi) d.classList.toggle('sel'); else { opts.forEach((x) => x.classList.remove('sel')); d.classList.add('sel'); } sb.disabled = !opts.some((x) => x.classList.contains('sel')); }; wrap.append(d); return d; });
    const sbw = el('div', 'submit'), sb = el('button', '', 'SUBMIT'); sb.disabled = true; sbw.append(sb);
    sb.onclick = () => { sel = 'done'; sb.disabled = true; res.push({ ok: q.options.every((o, k) => !!o.correct === opts[k].classList.contains('sel')), outcome: q.outcome }); if (++i < qs.length) question(); else results(); };
    root.append(wrap, sbw, el('div', 'owlbox', owl(170))); view.append(root); setUI({ strip, fill: i / qs.length });
  }
  function results() {
    reset(strip); const pct = Math.round((100 * res.filter((r) => r.ok).length) / qs.length), level = lv.find((l) => pct >= l[0])[1];
    const rows = (mod.outcomes || []).map((o) => { const rr = res.filter((r) => r.outcome === o.id); if (!rr.length) return ''; const p = Math.round((100 * rr.filter((r) => r.ok).length) / rr.length);
      return `<tr><td>${esc(o.text)}</td><td><div class="meter"><i style="width:${p}%"></i></div></td><td>${p}%</td><td>${p >= 60 ? '✓' : 'Revisit: ' + esc(o.topic || '')}</td></tr>`; }).join('');
    view.append(el('div', 'result', `<h2>Module assessment: results</h2><div class="big">${pct}%</div><p><b>${esc(level)}</b> (indicative level)</p><table class="lv"><tr><th>Outcome</th><th></th><th></th><th>Next step</th></tr>${rows}</table>`));
    setUI({ strip, next: true, banner: 'Click on Next to return to the module map.', fill: 1 }); ui.onNext = () => done({ score: pct, level });
  }
  intro();
}

gradeMenu();
window.ictl = { ctx, gradeMenu, courseMenu, strandMenu, moduleMap, runItem, progress, subjectMenu, setSubject, SUBJECTS };
