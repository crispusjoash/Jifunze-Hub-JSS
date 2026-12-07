const { app, BrowserWindow } = require('electron');
const fs = require('fs'), path = require('path');
const out = path.join(__dirname, '../test_screenshots/jss-notes'); fs.mkdirSync(out, { recursive: true });
const result = { status: 'RUNNING', errors: [] }, save = () => fs.writeFileSync(path.join(out, 'review-result.json'), JSON.stringify(result, null, 2)); save();
app.disableHardwareAcceleration();
app.whenReady().then(async () => {
  const win = new BrowserWindow({ width: 1350, height: 900, useContentSize: true, show: false, webPreferences: { offscreen: true, backgroundThrottling: false } });
  const run = code => win.webContents.executeJavaScript(code), pause = ms => new Promise(r => setTimeout(r, ms));
  try {
    await win.loadURL('http://localhost:5173/app/jss-image-review.html');
    for (let i = 0; i < 600; i++) {
      const state = await run(`({ready:!!window.jssReview,progress:document.getElementById('progress').textContent})`);
      if (state.progress.startsWith('Review could not load:')) throw Error(state.progress);
      if (state.ready) break;
      if (i % 10 === 0) { result.progress = state.progress; save(); }
      await pause(1000);
    }
    result.inventory = await run(`(()=>{if(!window.jssReview)throw Error('Review scan timed out');const r=jssReview.records;const grades=[...new Set(r.flatMap(r=>r.uses.map(u=>u.grade)))].sort();if(grades.join()!=='7,8,9')throw Error('A JSS grade is missing');return{images:r.length,grades,uses:r.reduce((n,r)=>n+r.uses.length,0)}})()`);
    await run(`(()=>{const grade=document.getElementById('grade');grade.value='7';grade.dispatchEvent(new Event('change'));const subject=document.getElementById('subject');subject.value='mathematics';subject.dispatchEvent(new Event('change'));if(!jssReview.filtered().length)throw Error('Grade 7 maths filter is empty');if(jssReview.filtered().some(r=>r.shown.some(u=>u.grade!==7||u.folder!=='mathematics')))throw Error('Filter mixed grades');const record=jssReview.filtered()[0];window.flagRef=record.ref;jssReview.mark(record.ref,'flagged','Test review note');document.getElementById('status').value='flagged';document.getElementById('status').dispatchEvent(new Event('change'));if(!jssReview.filtered().some(r=>r.ref===flagRef))throw Error('Flag was not saved');document.querySelector('.thumb').click();if(!document.getElementById('detail').open)throw Error('Image details did not open');})()`);
    await pause(900); fs.writeFileSync(path.join(out, 'review-detail.png'), (await win.capturePage()).toPNG());
    await run(`document.getElementById('close-detail').click();document.getElementById('status').value='';document.getElementById('status').dispatchEvent(new Event('change'));`);
    await pause(300); fs.writeFileSync(path.join(out, 'review-contact-sheet.png'), (await win.capturePage()).toPNG());
    await run(`document.querySelector('.thumb').click();document.querySelector('#occurrences article button').click();`);
    await pause(1200);
    await run(`(()=>{const f=document.getElementById('engine').contentWindow;if(!document.getElementById('preview').open||!f.document.querySelector('#view').children.length)throw Error('Lesson preview did not render');document.getElementById('close-preview').click();document.getElementById('close-detail').click();})()`);
    const ref = await run('flagRef'); await win.reload();
    for (let i = 0; i < 60 && !await run('!!window.jssReview'); i++) await pause(500);
    await run(`if(jssReview.status(${JSON.stringify(ref)})!=='flagged')throw Error('Review flag did not survive reload');jssReview.mark(${JSON.stringify(ref)},'unreviewed','');`);
    result.status = 'PASS';
  } catch (error) { result.status = 'FAIL'; result.errors.push(error.stack || String(error)); }
  save(); console.log(JSON.stringify(result)); app.exit(result.status === 'PASS' ? 0 : 1);
});
