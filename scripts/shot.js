// Visual test helper. Run with any Electron: electron scripts/shot.js <steps.json>
// steps: [{eval:"js", wait:ms, shot:"name"}] against http://localhost:5173/app/index.html (start scripts/serve.js first).
const { app, BrowserWindow, powerSaveBlocker } = require('electron');
const fs = require('fs'), path = require('path'), os = require('os');
const out = path.join(__dirname, '..', 'test_screenshots'); fs.mkdirSync(out, { recursive: true });
const steps = JSON.parse(fs.readFileSync(process.argv[process.argv.length - 1], 'utf8'));
app.disableHardwareAcceleration();
if(process.platform==='win32')app.setAppUserModelId('com.jifunzehub.jss.validation');
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const bounded = (promise,ms,label) => {
  let timer;
  return Promise.race([promise,new Promise((_,reject)=>{timer=setTimeout(()=>reject(new Error(label+' timed out')),ms);})]).finally(()=>clearTimeout(timer));
};
app.whenReady().then(async () => {
  const awake=powerSaveBlocker.start('prevent-app-suspension');app.once('will-quit',()=>{if(powerSaveBlocker.isStarted(awake))powerSaveBlocker.stop(awake)});
  const win = new BrowserWindow({ width: 1014, height: 653, useContentSize: true, show: true, skipTaskbar:false, icon:path.join(__dirname,'../branding/icon.ico'), backgroundColor:'#24113d', webPreferences: { backgroundThrottling:false } });
  let releaseFront;
  const bringTestToFront=()=>{
    if(win.isDestroyed())return;
    if(win.isMinimized())win.restore();
    win.setSkipTaskbar(false);win.show();win.setAlwaysOnTop(true);win.moveTop();win.focus();
    clearTimeout(releaseFront);
    releaseFront=setTimeout(()=>{if(!win.isDestroyed()){win.setAlwaysOnTop(false);win.focus();}},2000);
  };
  win.once('closed',()=>clearTimeout(releaseFront));
  win.on('page-title-updated',event=>event.preventDefault());
  win.once('ready-to-show',bringTestToFront);
  const errs = []; win.webContents.on('console-message', (_e, lvl, msg, line) => { if(msg.startsWith('JSS_TEST'))console.log(msg); if (lvl >= 2 && !msg.startsWith('Electron Security Warning')) errs.push(`${msg} (${line})`); });
  console.log('JSS_TEST loading app');
  await bounded(win.loadURL('http://localhost:' + (process.env.PORT || 5173) + '/app/index.html' + (process.env.COVER ? '' : '?nocover=1')),60000,'App loading'); win.setTitle('Jifunze Hub JSS - LIVE TEST');win.center();bringTestToFront();
  await sleep(500);bringTestToFront();
  fs.writeFileSync(path.join(out,'o','window-state.json'),JSON.stringify({visible:win.isVisible(),focused:win.isFocused(),title:win.getTitle(),bounds:win.getBounds(),pid:process.pid,headless:app.commandLine.hasSwitch('headless')}));
  fs.writeFileSync(path.join(out,'o','runtime-version.json'),JSON.stringify({electronBinary:process.execPath,electronVersion:process.versions.electron,windows:process.platform==='win32'?'Windows':process.platform,windowsVersion:os.release(),windowsBuild:os.release().split('.').pop()},null,2));
  console.log('JSS_TEST WINDOW '+JSON.stringify({visible:win.isVisible(),focused:win.isFocused(),minimized:win.isMinimized(),bounds:win.getBounds(),handle:win.getNativeWindowHandle().toString('hex')}));
  console.log('JSS_TEST capturing startup frame');
  fs.writeFileSync(path.join(out,'o','live-renderer.png'),(await bounded(win.capturePage(),15000,'Startup screenshot')).toPNG());
  console.log('JSS_TEST startup frame captured');
  await sleep(800);
  for (const s of steps) {
    if (s.eval) { try { const r = await win.webContents.executeJavaScript(s.eval); if (r !== undefined) console.log('eval =>', JSON.stringify(r)); } catch (e) { console.log('EVAL ERROR', e.message); errs.push('eval: ' + e.message); try { fs.writeFileSync(path.join(out, path.basename(process.argv[process.argv.length - 1], '.json') + '-failure.png'), (await bounded(win.capturePage(),5000,'Failure screenshot')).toPNG()); } catch(captureError) { console.log('DIAGNOSTIC ERROR',captureError.message); } } }
    await sleep(s.wait || 600);
    if (s.shot) { fs.writeFileSync(path.join(out, s.shot + '.png'), (await bounded(win.capturePage(),15000,'Requested screenshot')).toPNG()); console.log('shot', s.shot); }
  }
  console.log('ERRORS', JSON.stringify(errs)); app.quit();
}).catch(error=>{console.log('JSS_TEST HELPER ERROR '+error.message);console.error(error.stack||error.message);app.exit(1);});
