const {app,BrowserWindow}=require('electron'),fs=require('fs'),path=require('path');
app.on('window-all-closed',()=>{});
const out=path.join(__dirname,'../test_screenshots/chess-scene');fs.mkdirSync(out,{recursive:true});app.setPath('userData',path.join(out,'profile-'+Date.now()));app.commandLine.appendSwitch('disable-backgrounding-occluded-windows');
const report={checks:[],views:[],errors:[]},check=(name,pass,detail)=>{report.checks.push({name,pass:!!pass,detail});if(!pass)throw Error(name+' '+JSON.stringify(detail))};
app.whenReady().then(async()=>{try{
 for(const [name,width,height]of [['wide',1598,626],['desktop',1280,800],['phone',844,390],['portrait',390,760]]){
  const win=new BrowserWindow({width,height,useContentSize:true,show:true,webPreferences:{backgroundThrottling:false,partition:'scene-'+name}});
  win.webContents.on('console-message',(_,level,message)=>{if(level>=3)report.errors.push(message)});
  await win.loadURL('http://localhost:8766/app/chess/index.html');
  const result=await win.webContents.executeJavaScript(`(async()=>{const c=__chess,pause=ms=>new Promise(r=>setTimeout(r,ms));c.cfg.mode='two';c.cfg.flip=false;c.prefs.detail='high';c.prefs.animations=false;c.prefs.theme='marble';c.prefs.pieces='porcelain';c.newGame();c.setView(true);for(let i=0;i<200&&!c.r3;i++)await pause(100);if(!c.r3)throw Error('No 3D renderer');await c.r3.artReady;await pause(300);
   for(const [from,to]of [['e2','e4'],['d7','d5'],['e4','d5'],['d8','d5']])c.doMove(from,to);await pause(100);c.r3.renderNow();
   const both=c.r3.capturedState,canvas=c.r3.canvas.getBoundingClientRect(),corners=['a1','h1','a8','h8'].map(s=>c.r3.squareScreen(s)),heads=['e1','e8'].map(s=>c.r3.squareScreen(s,2.1));
   const inside=p=>p.x>=canvas.left-1&&p.x<=canvas.right+1&&p.y>=canvas.top-1&&p.y<=canvas.bottom+1;const footprint=(Math.max(...corners.map(p=>p.y))-Math.min(...corners.map(p=>p.y)))/canvas.height;
   document.querySelector('#undo').click();await pause(40);const undo=c.r3.capturedState;c.saveGame();c.showMenu();c.resumeGame();await pause(50);const resume=c.r3.capturedState;
   document.querySelector('#turn').click();await pause(50);c.r3.renderNow();const flipped=c.r3.capturedState;
   c.newGame();const cleared=c.r3.capturedState;
   for(const [from,to]of [['e2','e4'],['a7','a6'],['e4','e5'],['d7','d5'],['e5','d6']])c.doMove(from,to);await pause(50);const enPassant=c.r3.capturedState;
   const pcs=c.game.board().flat().filter(Boolean).map(p=>({sq:p.square,type:p.type,color:p.color})),captures=['w','b'].flatMap(color=>Array.from({length:15},(_,i)=>({id:color+i,color,type:['p','p','p','p','p','p','p','p','n','n','b','b','r','r','q'][i]})));
   c.r3.update({gameId:999,pieces:pcs,captures,sel:null,targets:[],last:null,check:null,flipped:false});await pause(50);c.r3.renderNow();
   const full=c.r3.capturedState;c.newGame();for(const [a,b]of [['e2','e4'],['d7','d5'],['e4','d5'],['d8','d5']])c.doMove(a,b);await pause(50);c.r3.renderNow();return {both,undo,resume,flipped,cleared,enPassant,full,art:c.r3.artState,inside:corners.concat(heads).every(inside),footprint,canvas:{width:canvas.width,height:canvas.height}};
  })()`);
  check(name+' captures sit on both 3D side rails',result.both.length===2&&result.both.some(p=>p.color==='b'&&p.x< -4)&&result.both.some(p=>p.color==='w'&&p.x>4),result.both);
  check(name+' original models, shaders and packed environment are active',result.art.source==='titans'&&result.art.materials==='original-shader-port'&&result.art.environmentActive&&result.art.environmentMipLevels===9&&result.art.environmentPacked,result.art);
  check(name+' undo removes the correct captured piece',result.undo.length===1&&result.undo[0].color==='b',result.undo);
  check(name+' resume and turn preserve capture identities',JSON.stringify(result.resume.map(p=>p.id))===JSON.stringify(result.undo.map(p=>p.id))&&JSON.stringify(result.flipped.map(p=>p.id))===JSON.stringify(result.undo.map(p=>p.id)),result.resume);
  check(name+' new game clears side rails',result.cleared.length===0,result.cleared);
  check(name+' en passant adds the captured pawn',result.enPassant.length===1&&result.enPassant[0].color==='b'&&result.enPassant[0].type==='p',result.enPassant);
  check(name+' full capture rails have unique non-overlapping slots',result.full.length===30&&new Set(result.full.map(p=>p.x+','+p.z)).size===30,result.full.length);
  check(name+' camera keeps playing squares and tall kings visible',result.inside,result);
  if(name==='wide'||name==='desktop')check(name+' playing board fills at least 58% of canvas height',result.footprint>=.58,result.footprint);
  fs.writeFileSync(path.join(out,name+'.png'),(await win.capturePage()).toPNG());report.views.push({name,...result});win.destroy();console.log('SCENE PASS',name);
 }
 report.status=report.errors.length?'FAIL':'PASS';
 }catch(e){report.status='FAIL';report.errors.push(e.stack)}fs.writeFileSync(path.join(out,'result.json'),JSON.stringify(report,null,2));console.log(report.status,report.checks.length,report.errors);app.exit(report.status==='PASS'?0:1)});
