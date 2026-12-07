// Run with Electron while scripts/serve.js is running. Optional argument: output directory.
const { app, BrowserWindow } = require('electron');
const fs = require('fs'), path = require('path');
const requested = process.argv.at(-1);
const out = path.resolve(requested && !requested.endsWith('.cjs') && !requested.startsWith('--') ? requested : path.join(__dirname, '..', 'test_screenshots', 'silent-notes'));
fs.mkdirSync(out, { recursive: true });
const report = { passed: [], errors: [] };
const save = () => fs.writeFileSync(path.join(out, 'result.json'), JSON.stringify(report, null, 2));
save(); app.disableHardwareAcceleration();
app.whenReady().then(async () => {
  const win = new BrowserWindow({ width: 1014, height: 653, useContentSize: true, show: false, webPreferences: { offscreen: true, backgroundThrottling: false } });
  const run = code => win.webContents.executeJavaScript(code);
  const check = async (name, code) => { const result = await run(`(async()=>{${code}})()`); report.passed.push({ name, result }); save(); };
  const shot = async name => {
    // Allow the offscreen compositor and the app's page entrance to settle.
    await new Promise(resolve => setTimeout(resolve, 1200));
    fs.writeFileSync(path.join(out, name + '.png'), (await win.capturePage()).toPNG());
  };
  try {
    await win.loadURL('http://localhost:' + (process.env.PORT || 5173) + '/app/index.html?nocover=1');
    await run(`(async()=>{window.check=(value,message)=>{if(!value)throw Error(message)}; window.delay=ms=>new Promise(r=>setTimeout(r,ms));
      window.testHidden=false; Object.defineProperty(document,'hidden',{configurable:true,get:()=>testHidden});
      window.voiceCalls=0; window.soundCalls=[]; speechSynthesis.speak=()=>voiceCalls++; sfx.play=kind=>soundCalls.push(kind);
      window.pilotMod=await(await fetch('../content/grade8/mathematics/1-1-integers.json')).json();
      window.pilotPages=pilotMod.topics[0].items.find(i=>i.id==='nc').pages;
      ictl.setSubject(ictl.SUBJECTS.find(s=>s.id==='math8'));ictl.ctx.mod=pilotMod;
      window.openPilot=(i=0)=>playLesson(pilotMod,{pages:[pilotPages[i]]},'Silent integer notes',()=>{});
      openPilot();})()`);
    await check('Autoplay starts silently with full captions and no Play gate', `await delay(900);const s=document.querySelector('.silent-notes');check(s.dataset.state==='playing','Did not start automatically');check(s.dataset.scene==='0','Wrong opening scene');check(!document.querySelector('.mv-btn'),'Legacy Play gate present');check(s.querySelector('.sn-caption p').textContent===pilotPages[0].story.beats[0].caption,'Caption missing');check(voiceCalls===0&&soundCalls.length===0,'Opening scene requested audio');return true;`);
    await shot('01-integers');
    await check('Back at the start keeps the current player alive', `document.querySelector('#back').click();await delay(200);const s=document.querySelector('.silent-notes');check(s.dataset.state==='playing','Back at start stopped playback');check(parseFloat(s.querySelector('.sn-progress i').style.width)>0,'Back at start disposed the timer');return true;`);
    await check('Pause freezes the timeline; Resume advances it silently', `const s=document.querySelector('.silent-notes'),before=soundCalls.length;s.querySelector('.sn-pause').click();const width=s.querySelector('.sn-progress i').style.width;await delay(900);check(s.dataset.state==='paused','Pause failed');check(s.querySelector('.sn-progress i').style.width===width,'Progress moved while paused');s.querySelector('.sn-pause').click();await delay(6800);check(+s.dataset.scene>0,'Autoplay did not advance');check(soundCalls.length===before,'Playback requested sound');return true;`);
    await check('Replay and keyboard pause', `const s=document.querySelector('.silent-notes');s.querySelector('.sn-replay').click();check(s.dataset.scene==='0','Replay did not reset');s.dispatchEvent(new KeyboardEvent('keydown',{code:'Space',bubbles:true}));check(s.dataset.state==='paused','Space did not pause');return true;`);
    await check('Next and Back remain available inside the scene', `document.querySelector('#next').click();let s=document.querySelector('.silent-notes');check(s.dataset.scene==='1'&&s.dataset.state==='paused','Next failed');document.querySelector('#back').click();check(s.dataset.scene==='0','Back failed');return true;`);
    await check('All seven notes cards and every scene render without caption overflow', `let count=0;const norm=s=>s.replace(/\\s+/g,' ').trim();for(let p=0;p<pilotPages.length;p++){openPilot(p);await delay(50);const s=document.querySelector('.silent-notes');for(let b=0;b<pilotPages[p].story.beats.length;b++){s.querySelectorAll('.sn-scenes button')[b].click();await delay(35);const actual=s.querySelector('.sn-caption p').textContent,expected=pilotPages[p].story.beats[b].caption;check(norm(actual)===norm(expected),'Caption mismatch on card '+p+' scene '+b+': '+actual+' / '+expected);const c=s.querySelector('.sn-caption');check(c.scrollHeight<=c.clientHeight+2,'Caption overflow on card '+p+' scene '+b);check(!s.querySelector('audio,video'),'Media element added');count++;}}return {cards:pilotPages.length,scenes:count};`);
    await check('Lift correctly moves to +5 and then -3', `openPilot(3);await delay(100);const s=document.querySelector('.silent-notes'),buttons=s.querySelectorAll('.sn-scenes button');buttons[1].click();check(s.querySelector('.sn-floor.on').dataset.floor==='5','Wrong positive floor');buttons[2].click();check(s.querySelector('.sn-floor.on').dataset.floor==='-3','Wrong basement');return true;`);
    await shot('02-lift');
    await check('Sea-level examples use their actual measurements', `openPilot(5);await delay(100);document.querySelectorAll('.sn-scenes button')[1].click();check(document.querySelector('.sn-sea-value').textContent==='+1,850 m','Wrong Nakuru height');check(document.querySelector('.sn-depth-value').textContent==='−12 m','Wrong diver depth');return true;`);
    await shot('03-sea-level');
    await check('The bill produces the correct negative balance', `openPilot(4);await delay(100);document.querySelectorAll('.sn-scenes button')[2].click();check(document.querySelector('.sn-money-value').textContent==='−250','Incorrect balance');return true;`);
    await shot('04-money');
    await check('Temperature sequence stays mathematically correct', `openPilot(6);await delay(100);const buttons=document.querySelectorAll('.sn-scenes button');for(const [i,t] of [[1,'−4°C'],[2,'+5°C'],[3,'−2°C']]){buttons[i].click();check(document.querySelector('.sn-reading').textContent===t,'Wrong temperature');}return true;`);
    await shot('05-temperature');
    await check('Decimals and mixed numbers are not labelled integers', `openPilot(2);await delay(100);const buttons=document.querySelectorAll('.sn-scenes button');buttons[buttons.length-1].click();check(document.querySelectorAll('.sn-tile.sn-integer').length===4,'Wrong integer count');check(document.querySelectorAll('.sn-tile.sn-fraction').length===2,'Fraction classification missing');return true;`);
    await shot('06-whole-numbers');
    await check('A card finishes and holds its final scene', `openPilot(4);await delay(50);const s=document.querySelector('.silent-notes'),b=s.querySelectorAll('.sn-scenes button');b[b.length-1].click();s.querySelector('.sn-pause').click();const beat=pilotPages[4].story.beats.at(-1);await delay(Math.max(6500,2300+beat.caption.length*48)+500);check(s.dataset.state==='ended','Final scene did not stop');check(s.querySelector('.sn-pause').disabled,'Finished state not reflected');return true;`);
    await check('Leaving a card cleans up its playback', `openPilot();await delay(100);const old=document.querySelector('.silent-notes');ictl.gradeMenu();await delay(100);const value=old.querySelector('.sn-progress i').style.width;await delay(350);check(old.querySelector('.sn-progress i').style.width===value,'Detached player kept advancing');return true;`);
    await check('No narration or lesson audio (existing navigation clicks retained)', `check(voiceCalls===0,'Narration was requested');check(soundCalls.every(kind=>kind==='click'),'Lesson audio was requested');return {voiceCalls,existingNavigationClicks:soundCalls.length};`);
    await check('Reduced motion starts paused with complete readable content', `window.realMatchMedia=window.matchMedia;window.matchMedia=q=>q==='(prefers-reduced-motion: reduce)'?{matches:true,addEventListener(){},removeEventListener(){}}:realMatchMedia(q);openPilot();await delay(100);const s=document.querySelector('.silent-notes');check(s.dataset.state==='paused','Reduced motion autoplayed');check(s.classList.contains('sn-reduced'),'Reduced motion styles missing');check(s.querySelector('.sn-caption p').textContent.length>20,'Reduced motion caption missing');document.querySelector('#next').click();check(s.dataset.scene==='1','Reduced motion Next failed');ictl.gradeMenu();window.matchMedia=realMatchMedia;return true;`);
    await check('JSS rollout includes Grade 7', `ictl.setSubject(ictl.SUBJECTS.find(s=>s.id==='math8'));ictl.ctx.mod=pilotMod;const other=pilotMod.topics[1].items.find(i=>i.id==='nc');playLesson(pilotMod,{pages:[other.pages[0]]},'Other topic',()=>{});await delay(300);check(document.querySelector('.silent-notes'),'Grade 8 topic not converted');ictl.setSubject(ictl.SUBJECTS.find(s=>s.id==='math7'));playLesson(pilotMod,{pages:[pilotPages[0]]},'Other grade',()=>{});await delay(300);check(document.querySelector('.silent-notes')&&!document.querySelector('.mv-btn'),'Grade 7 movie player missing');return true;`);
    report.status = 'PASS';
  } catch (error) { report.status = 'FAIL'; report.errors.push(error.stack || String(error)); }
  save(); console.log(JSON.stringify(report)); app.exit(report.errors.length ? 1 : 0);
}).catch(error => { report.status = 'FAIL'; report.errors.push(error.stack || String(error)); save(); app.exit(1); });
