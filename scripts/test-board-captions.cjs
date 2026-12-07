const {app,BrowserWindow}=require('electron'),fs=require('fs'),path=require('path');
app.disableHardwareAcceleration();const root=path.resolve(__dirname,'..'),out=path.join(root,'test_screenshots/picture-context');fs.mkdirSync(out,{recursive:true});app.setPath('userData',path.join(out,'captions-profile-'+process.versions.electron));
const captions=new Set();let example;
for(const grade of [7,8,9])for(const folder of fs.readdirSync(path.join(root,'content',`grade${grade}`))){
 const dir=path.join(root,'content',`grade${grade}`,folder);if(folder.startsWith('_')||!fs.statSync(dir).isDirectory())continue;
 for(const file of fs.readdirSync(dir).filter(f=>/^\d+-\d+-.*\.json$/.test(f))){const m=JSON.parse(fs.readFileSync(path.join(dir,file),'utf8'));
  for(const t of m.topics)for(const item of t.items)for(const p of item.pages||[])if(p.type==='board')for(const [bi,b]of(p.beats||[]).entries()){
   const text=b.full||b.say||'';if(text)captions.add(text);
   if(grade===8&&folder==='social-studies'&&b.full?.includes('Kanem-Bornu'))example={grade,folder,m,t,p,bi};
  }
 }
}
async function check(captions,example,measureCorpus=true){
 const assert=(value,message)=>{if(!value)throw Error(message)},normal=s=>s.replace(/\^3√/g,'∛').replace(/\\f\{([^|}]*)\|([^}]*)\}/g,'($1/$2)').replace(/<\/?[bi]>/gi,'').replace(/\s+/g,' ').trim();
 await document.fonts.load('bold 28px Kalam');await document.fonts.ready;
 const g=document.createElement('canvas').getContext('2d'),api=ictlBoardCaptions,errors=[];let multipage=0,maxPages=0;
 for(const [index,text]of(measureCorpus?captions:[]).entries()){const lay=api.layout(g,text);const pages=lay.pages.length;if(pages>1&&index<captions.length-2)multipage++;maxPages=Math.max(pages,maxPages);
  const drawn=lay.lines.flat().map(t=>t.w).join('');if(normal(drawn)!==normal(text))errors.push({problem:'Lost caption text',text,drawn});
  for(const line of lay.lines)for(const token of line)if(!/^\s+$/.test(token.w)&&token.x+token.wd>api.width+.1)errors.push({problem:'Caption runs off board',text});
  if(lay.lines.length&&api.lastBaseline+g.measureText(drawn).actualBoundingBoxDescent>640.5)errors.push({problem:'Caption below canvas',text});
 }
 const radical=api.layout(g,'√\\f{121|169} and ^3√27').lines.flat().map(t=>t.w).join('');assert(radical==='√(121/169) and ∛27','Raw maths markers in board caption');
 assert(example,'Missing real clipped-caption fixture');ictlFast=false;ictl.setSubject(ictl.SUBJECTS.find(s=>s.base.includes('/grade8/social-studies/')));ictl.ctx.mod=example.m;
 const before=JSON.stringify(example.p),beat=example.p.beats[example.bi];playLesson(example.m,{pages:[example.p]},'Caption regression',()=>{});
 await new Promise(r=>setTimeout(r,500));__board.seek(example.bi,1);assert(__board.captionPages>1,'Full explanation was not paginated');
 const parts=[];for(let i=0;i<__board.captionPages;i++){assert(__board.k===example.bi,'Caption Next skipped the drawing');const canvas=document.querySelector('.bd2 canvas'),box=canvas.getBoundingClientRect(),bar=document.querySelector('.bd-ctrl').getBoundingClientRect(),limit=(bar.top-box.top)*canvas.height/box.height,bounds=__board.captionBounds;assert(bounds.lastBaseline+bounds.descent<=limit+.5,'Footer covers caption text');parts.push(canvas.getAttribute('aria-label'));if(i<__board.captionPages-1)document.querySelector('.vb-f5').click();}
 assert(normal(parts.join(''))===normal(beat.full),'Learner cannot read the complete explanation');assert(parts.join('').includes('Kanem-Bornu'),'Recovered words missing');
 const last=__board.captionPage;document.querySelector('.vb-b5').click();assert(__board.captionPage===last-1,'Back did not return to the previous caption part');
 assert(JSON.stringify(example.p)===before,'Caption pager mutated source');
 const canvas=document.querySelector('.bd2 canvas'),pixels=canvas.getContext('2d').getImageData(40,510,1200,100).data;let ink=0;for(let i=0;i<pixels.length;i+=4)if(pixels[i]>150&&pixels[i+1]>150)ink++;assert(ink>100,'Caption text was not painted on the canvas');
 return {captions:measureCorpus?captions.length-2:0,fixtures:measureCorpus?2:0,multipage,maxPages,realCaptionParts:parts.length,errors};
}
app.whenReady().then(async()=>{const w=new BrowserWindow({width:1100,height:740,show:false,webPreferences:{offscreen:true,backgroundThrottling:false}}),report={status:'RUNNING',runtime:process.versions.electron};try{
 await w.loadURL('http://localhost:5173/app/index.html?nocover=1');report.result=await w.webContents.executeJavaScript(`(${check.toString()})(${JSON.stringify([...captions,...['x < 5 and y > 2','汉字'.repeat(150)]])},${JSON.stringify(example)})`);report.status=report.result.errors.length?'FAIL':'PASS';
 w.setContentSize(800,600);report.smallScreen=await w.webContents.executeJavaScript(`(${check.toString()})(${JSON.stringify([...captions,...['x < 5 and y > 2','汉字'.repeat(150)]])},${JSON.stringify(example)},false)`);if(report.smallScreen.errors.length)report.status='FAIL';
 // Export the actual canvas: capturePage can return a stale compositor frame
 // for a hidden offscreen window, despite the canvas pixel assertions passing.
 const canvasImage=await w.webContents.executeJavaScript("document.querySelector('.bd2 canvas').toDataURL('image/png')");fs.writeFileSync(path.join(out,'caption-example.png'),Buffer.from(canvasImage.split(',')[1],'base64'));
}catch(e){report.status='FAIL';report.error=e.stack;}
fs.writeFileSync(path.join(out,'captions.json'),JSON.stringify(report,null,2));fs.writeFileSync(path.join(out,'captions-'+process.versions.electron+'.json'),JSON.stringify(report,null,2));console.log(JSON.stringify({status:report.status,captions:report.result?.captions,multipage:report.result?.multipage,issues:report.result?.errors.length,error:report.error}));app.exit(report.status==='PASS'?0:1)});
