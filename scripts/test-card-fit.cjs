const {app,BrowserWindow}=require('electron'),fs=require('fs'),path=require('path');
app.disableHardwareAcceleration();const root=path.join(__dirname,'..'),out=path.join(root,'test_screenshots/card-fit');fs.mkdirSync(out,{recursive:true});
const samples=new Map();
for(const e of JSON.parse(fs.readFileSync(path.join(root,'app/jss-review-index.json'),'utf8')).entries){
 const m=JSON.parse(fs.readFileSync(path.join(root,`content/grade${e.grade}/${e.folder}/${e.file}`),'utf8'));
 for(const [ti,t]of(m.topics||[]).entries())for(const [ii,item]of t.items.entries())for(const [pi,p]of(item.pages||[]).entries()){
  if(p.type!=='npad'||e.grade===9&&e.folder==='pre-technical'&&/^1-[123]/.test(e.file))continue;
  const kind=p.ptWalkthrough?'foundations':p.learningModel?'model':p.guidedPractice?'practice':p.work?'working':'notes',key=e.grade+'/'+e.folder+'/'+kind,rank=JSON.stringify(p.work||p.steps).length;
  if(!samples.has(key)||samples.get(key).rank<rank)samples.set(key,{...e,ti,ii,pi,kind,rank});
 }
}
async function audit(entries,processFont,quick=false){
 const assert=(v,m)=>{if(!v)throw Error(m)},pause=()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))),clean=s=>s.replace(/\s/g,''),modules=new Map(),report={cards:0,parts:0,continuations:0,issues:[]};
 assert(!window.ictlMathLab&&!window.ictlDiagramExplorer,'Removed explorers still loaded');
 for(const e of entries){
  const key=e.grade+'/'+e.folder+'/'+e.file;if(!modules.has(key))modules.set(key,await(await fetch('../content/grade'+key)).json());const m=modules.get(key),p=m.topics[e.ti].items[e.ii].pages[e.pi],original=JSON.stringify(p);ictl.setSubject(ictl.SUBJECTS.find(s=>s.base.includes('/grade'+e.grade+'/'+e.folder+'/')));ictl.ctx.mod=m;
  document.getElementById('frame').style.setProperty('--fs',processFont);playLesson(m,{pages:[p]},'Card fit check',()=>{});await pause();
  const continuation=ictlCardFit.pagers(document.getElementById('view')).find(p=>p.pages.length>1);
  if(continuation){document.getElementById('next').click();await pause();assert(continuation.index===1,'Next skipped a continuation');document.getElementById('back').click();await pause();assert(continuation.index===0,'Back skipped a continuation');}
  if(e.kind==='practice'){const root=document.querySelector('.guided-practice'),check=root.querySelector('input[type=checkbox]');check.click();assert(root.querySelector('.sn-status').textContent.startsWith('1 /'),'Checklist event was lost');root.querySelector('.gp-controls button').click();await pause();assert(!root.querySelector('input[type=checkbox]').checked,'Reset left a checkbox selected');}
  for(let step=0;step<3;step++){
   ictlCardFit.scan(document.getElementById('view'));await pause();const pagers=ictlCardFit.pagers(document.getElementById('view'));for(const panel of document.querySelectorAll('.sn-caption,.ml-copy,.pt-copy,.gp-task,.sn-working'))assert(panel.scrollHeight<=panel.clientHeight+2,'Card panel overflow '+key+' '+panel.className);
   for(const pager of pagers){
    const actual=pager.pages.map(part=>part.map(n=>n.textContent).join('')).join('');assert(clean(actual)===clean(pager.sourceText),'Source text lost '+key+' '+p.title);
    if(pager.pages.length>1)report.continuations++;
    while(pager.index>0)pager.move(-1);
    do{const box=pager.viewport,sheet=box.firstElementChild;report.parts++;if(sheet.scrollHeight>box.clientHeight+2||sheet.scrollWidth>box.clientWidth+2)report.issues.push({key,title:p.title,node:pager.node.className,part:pager.index+1,height:[sheet.scrollHeight,box.clientHeight],width:[sheet.scrollWidth,box.clientWidth],text:sheet.textContent.slice(0,160)})}while(pager.move(1));
    while(pager.index>0)pager.move(-1);
   }
   assert(!document.querySelector('.sn-math-lab,.sn-inspect-parts'),'Extra explorer control remains');
   if(step<2)document.getElementById('next').click();
  }
  if(quick){const full=[...document.querySelectorAll('#view button')].find(b=>/^(Full notes|Read full notes)$/.test(b.textContent));if(full){full.click();await pause();for(const pager of ictlCardFit.pagers(document.getElementById('view')).filter(p=>p.node.closest('.tw-notes,.ml-notes,.pt-notes-panel'))){assert(clean(pager.pages.map(part=>part.map(n=>n.textContent).join('')).join(''))===clean(pager.sourceText),'Full notes lost text');do{assert(pager.viewport.firstElementChild.scrollHeight<=pager.viewport.clientHeight+2,'Full notes overflow')}while(pager.move(1));}}}
  assert(original===JSON.stringify(p),'Pagination mutated source '+key);report.cards++;
 }
 assert(!report.issues.length,JSON.stringify(report.issues.slice(0,12)));return report;
}
app.whenReady().then(async()=>{
 const win=new BrowserWindow({width:1014,height:653,show:false,useContentSize:true,webPreferences:{offscreen:true,backgroundThrottling:false}}),report={status:'RUNNING'};
 const quick=process.argv.includes('--quick'),chosen=quick?[...new Map([...samples.values()].map(e=>[e.kind,e])).values()]:[...samples.values()];
 try{await win.loadURL('http://localhost:5173/app/index.html?nocover=1');report.audit=await win.webContents.executeJavaScript(`(${audit.toString()})(${JSON.stringify(chosen)},'1.2',${quick})`);report.status='PASS';await new Promise(r=>setTimeout(r,700));fs.writeFileSync(path.join(out,quick?'interaction.png':'card.png'),(await win.capturePage()).toPNG())}catch(e){report.status='FAIL';report.error=e.stack}
 fs.writeFileSync(path.join(out,quick?'interaction-result.json':'result.json'),JSON.stringify(report,null,2));console.log(JSON.stringify(report));app.exit(report.status==='PASS'?0:1);
});
