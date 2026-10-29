// Visual test helper. Run with any Electron: electron scripts/shot.js <steps.json>
// steps: [{eval:"js", wait:ms, shot:"name"}] against http://localhost:5173/app/index.html (start scripts/serve.js first).
const { app, BrowserWindow } = require('electron');
const fs = require('fs'), path = require('path');
const out = path.join(__dirname, '..', 'test_screenshots'); fs.mkdirSync(out, { recursive: true });
const steps = JSON.parse(fs.readFileSync(process.argv[process.argv.length - 1], 'utf8'));
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
app.whenReady().then(async () => {
  const win = new BrowserWindow({ width: 1014, height: 653, useContentSize: true, show: false, webPreferences: { offscreen: true, backgroundThrottling: false } });
  const errs = []; win.webContents.on('console-message', (_e, lvl, msg, line) => { if (lvl >= 2) errs.push(`${msg} (${line})`); });
  await win.loadURL('http://localhost:5173/app/index.html' + (process.env.COVER ? '' : '?nocover=1')); await sleep(800);
  for (const s of steps) {
    if (s.eval) { try { const r = await win.webContents.executeJavaScript(s.eval); if (r !== undefined) console.log('eval =>', JSON.stringify(r)); } catch (e) { console.log('EVAL ERROR', e.message); errs.push('eval: ' + e.message); } }
    await sleep(s.wait || 600);
    if (s.shot) { fs.writeFileSync(path.join(out, s.shot + '.png'), (await win.capturePage()).toPNG()); console.log('shot', s.shot); }
  }
  console.log('ERRORS', JSON.stringify(errs)); app.quit();
});
