const {app,BrowserWindow}=require('electron'),fs=require('fs'),path=require('path');
app.on('window-all-closed',()=>{});
const base=process.env.CHESS_TEST_URL||'http://localhost:8766',out=path.join(__dirname,'../test_screenshots/chess-titans');fs.mkdirSync(out,{recursive:true});
app.setPath('userData',path.join(out,'profile-'+Date.now()));
const pause=ms=>new Promise(r=>setTimeout(r,ms)),report={checks:[],views:[],errors:[]};
const check=(name,pass,detail)=>{report.checks.push({name,pass:!!pass,detail});if(!pass)throw Error(name+' '+JSON.stringify(detail));};
app.whenReady().then(async()=>{
 try{
  for(const options of [{name:'desktop-wood',width:1160,height:800,quality:'high',theme:'walnut'},{name:'desktop-marble',width:1160,height:800,quality:'high',theme:'marble'},{name:'phone-landscape',width:844,height:390,quality:'low',theme:'walnut'},{name:'phone-portrait',width:390,height:760,quality:'low',theme:'walnut'},{name:'missing-models',width:1100,height:740,quality:'high',blocked:'models-'},{name:'missing-texture',width:1100,height:740,quality:'high',blocked:'wooddark.png'}]){
   console.log('TITANS VIEW START',options.name);
   const win=new BrowserWindow({width:options.width,height:options.height,useContentSize:true,show:true,webPreferences:{backgroundThrottling:false,partition:'titans-art-'+options.name}});
   if(options.blocked)win.webContents.session.webRequest.onBeforeRequest({urls:[base+'/app/chess/assets/titans/*']},(details,callback)=>callback({cancel:details.url.includes(options.blocked)}));
   await win.loadURL(base+'/app/chess/index.html');
   console.log('TITANS VIEW LOADED',options.name);
   const result=await win.webContents.executeJavaScript(`(async()=>{
    const options=${JSON.stringify(options)},c=__chess,pause=ms=>new Promise(r=>setTimeout(r,ms));Object.defineProperty(navigator,'hardwareConcurrency',{configurable:true,value:options.quality==='low'?2:8});Object.defineProperty(navigator,'deviceMemory',{configurable:true,value:options.quality==='low'?2:8});
    c.cfg.mode='two';c.cfg.colour='w';c.prefs.detail=options.quality;c.prefs.theme=options.theme||'walnut';c.prefs.pieces='wood';c.newGame();c.setView(true);
    for(let n=0;n<300&&!c.view3d;n++)await pause(100);if(!c.view3d)throw Error('3D unavailable');await c.r3.artReady;await pause(500);c.r3.renderNow();
    const art=c.r3.artState,canvas=c.r3.canvas,r=canvas.getBoundingClientRect(),panel=document.getElementById('panel').getBoundingClientRect(),footer=document.getElementById('chess-footer').getBoundingClientRect();
    const tap=(square,height)=>{const p=c.r3.squareScreen(square,height);for(const type of ['pointerdown','pointerup'])canvas.dispatchEvent(new PointerEvent(type,{clientX:p.x,clientY:p.y,pointerId:1,bubbles:true}));};tap('e2',.8);tap('e4',.01);await pause(500);
    return {art,view3d:c.view3d,played:c.game.get('e4')?.type==='p',pieces:c.game.board().flat().filter(Boolean).length,canvas:{width:r.width,height:r.height},panelFits:panel.bottom<=footer.top+1,inner:{width:innerWidth,height:innerHeight},fen:c.game.fen()};
   })()`);
   check(options.name+' uses a live playable 3D board',result.view3d&&result.played&&result.pieces===32,result);
   if(options.blocked)check(options.name+' retains procedural fallback',result.art.source==='procedural'&&!!result.art.error,result.art);
   else {check(options.name+' loads original art at selected detail',result.art.source==='titans'&&result.art.quality===options.quality&&result.art.models.length===9&&result.art.triangles>10000,result.art);check(options.name+' fits controls and canvas',result.panelFits&&result.canvas.width>200&&result.canvas.height>120,result);}
   await pause(300);fs.writeFileSync(path.join(out,options.name+'.png'),(await win.capturePage()).toPNG());report.views.push({name:options.name,...result});console.log('TITANS VIEW PASS',options.name,JSON.stringify(result.art));win.destroy();
  }
  report.status='PASS';
 }catch(error){report.status='FAIL';report.errors.push(error.stack);}
 fs.writeFileSync(path.join(out,'result.json'),JSON.stringify(report,null,2));console.log('TITANS ART',report.status,report.checks.length,'checks',report.errors);app.exit(report.status==='PASS'?0:1);
});
