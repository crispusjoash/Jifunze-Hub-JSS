const {app,BrowserWindow}=require('electron'),fs=require('fs'),path=require('path');
app.commandLine.appendSwitch('use-angle','swiftshader');
app.commandLine.appendSwitch('enable-unsafe-swiftshader');
const out=path.join(__dirname,'../test_screenshots/chess-context-loss');fs.mkdirSync(out,{recursive:true});
app.setPath('userData',path.join(out,'profile-'+Date.now()));
const base=process.env.CHESS_TEST_URL||'http://localhost:8766';
async function checks(){
 const c=__chess,pause=ms=>new Promise(r=>setTimeout(r,ms)),results=[];
 const assert=(name,pass,detail)=>{results.push({name,pass:!!pass,detail});if(!pass)throw Error(name+' '+JSON.stringify(detail))};
 window.__contextChecks=results;
 const until=async(test,message)=>{for(let i=0;i<100;i++){if(test())return;await pause(100)}throw Error(message)};
 const context=renderer=>renderer.canvas.getContext('webgl2')||renderer.canvas.getContext('webgl');
 c.cfg.mode='two';c.cfg.colour='w';c.prefs.animations=true;c.newGame();c.setView(true);
 await until(()=>c.view3d&&c.r3?.canvas.width,'3D did not initialise');await c.r3.artReady;await pause(300);
 assert('Original models, shaders and environment loaded before context loss',c.r3.artState.source==='titans'&&c.r3.artState.materials==='original-shader-port'&&c.r3.artState.environmentActive&&c.r3.artState.environmentMipLevels===9,c.r3.artState);
 assert('Initial WebGL canvas is usable',!context(c.r3).isContextLost());
 c.doMove('e2','e4');c.doMove('e7','e5');await pause(500);
 const original=c.r3,extension=context(original).getExtension('WEBGL_lose_context');
 assert('Real GPU context-loss extension available',!!extension);
 extension.loseContext();await until(()=>!c.view3d,'Context loss did not fall back');
 assert('Context loss exposes a playable 2D board',document.querySelectorAll('#board .sq').length===64);
 c.click('g1');c.click('f3');const fen=c.game.fen(),saved=localStorage.getItem('jifunze.chess.saved');
 assert('Friend game remains playable after context loss',c.game.get('f3')?.type==='n');
 c.setView(true);await until(()=>c.view3d,'3D recovery did not initialise');await c.r3.artReady;await pause(400);
 assert('Returning to 3D replaces the lost renderer',c.r3!==original);
 assert('Recovered canvas has a live WebGL context',!context(c.r3).isContextLost());
 assert('Recovery restores original shaders and packed environment',c.r3.artState.source==='titans'&&c.r3.artState.materials==='original-shader-port'&&c.r3.artState.environmentActive&&c.r3.artState.environmentPacked,c.r3.artState);
 assert('Recovery preserves position and saved game',c.game.fen()===fen&&localStorage.getItem('jifunze.chess.saved')===saved);
 assert('Only one replacement canvas remains',document.querySelectorAll('#board3d canvas').length===1);
 c.r3.renderNow();
 // A second loss while the computer is thinking must not cancel the game.
 c.cfg.mode='cpu';c.cfg.level=1;c.cfg.colour='w';c.newGame();c.doMove('e2','e4');
 context(c.r3).getExtension('WEBGL_lose_context').loseContext();
 await until(()=>!c.view3d,'Second loss did not fall back');
 await until(()=>!c.thinking&&c.game.history().length===2,'Computer did not reply after context loss');
 assert('Computer reply survives loss of the 3D context',c.game.turn()==='w'&&c.game.history().length===2);
 const cpuFen=c.game.fen();c.setView(true);await until(()=>c.view3d,'Second recovery did not initialise');await c.r3.artReady;
 assert('Computer game survives returning to 3D',c.game.fen()===cpuFen&&!context(c.r3).isContextLost());
 c.saveGame();c.showMenu();c.resumeGame();await pause(400);
 assert('Resume after recovery retains the computer game',c.game.fen()===cpuFen&&c.cfg.mode==='cpu');
 // Failed recreation remains a working 2D game instead of a blank 3D panel.
 context(c.r3).getExtension('WEBGL_lose_context').loseContext();await until(()=>!c.view3d,'Third loss did not fall back');
 const create=window.Chess3D.create;window.Chess3D={...window.Chess3D,create:()=>null};
 c.setView(true);await pause(500);window.Chess3D={...window.Chess3D,create};
 assert('Unavailable WebGL keeps the 2D game visible',!c.view3d&&document.querySelectorAll('#board .sq').length===64&&c.game.fen()===cpuFen);
 return results;
}
app.whenReady().then(async()=>{
 const win=new BrowserWindow({width:1100,height:740,useContentSize:true,show:true,webPreferences:{backgroundThrottling:false,partition:'chess-context-regression'}});
 const report={status:'RUNNING',checks:[],consoleErrors:[]};
 win.webContents.on('console-message',(_e,l,m)=>{if(l===3&&!m.startsWith('Electron Security Warning'))report.consoleErrors.push(m)});
 try{await win.loadURL(base+'/app/chess/index.html');await win.webContents.executeJavaScript("window.__contextRuntimeErrors=[];window.addEventListener('error',e=>__contextRuntimeErrors.push({message:e.message,stack:e.error?.stack,file:e.filename,line:e.lineno}))");report.checks=await win.webContents.executeJavaScript(`(${checks.toString()})()`);await new Promise(r=>setTimeout(r,300));fs.writeFileSync(path.join(out,'recovered-game.png'),(await win.capturePage()).toPNG());report.runtimeErrors=await win.webContents.executeJavaScript('window.__contextRuntimeErrors');report.status=report.consoleErrors.length||report.runtimeErrors.length?'FAIL':'PASS';}
 catch(e){report.status='FAIL';report.error=e.stack;report.checks=await win.webContents.executeJavaScript('window.__contextChecks||[]').catch(()=>[]);}
 const suffix=process.env.CHESS_TEST_BASELINE?'baseline':'result';fs.writeFileSync(path.join(out,suffix+'.json'),JSON.stringify(report,null,2));console.log(JSON.stringify(report,null,2));app.exit(report.status==='PASS'?0:1);
});
