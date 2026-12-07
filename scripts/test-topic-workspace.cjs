const {app,BrowserWindow}=require('electron'),fs=require('fs'),path=require('path');app.disableHardwareAcceleration();const range={start:Number(process.env.JSS_AUDIT_START||0),end:Number(process.env.JSS_AUDIT_END||796)};const out=path.join(__dirname,'../test_screenshots/topic-workspace'+(process.env.JSS_AUDIT_START?'-'+range.start+'-'+range.end:''));fs.mkdirSync(out,{recursive:true});
async function audit(start=0,end=Infinity){
 const assert=(v,m)=>{if(!v)throw Error(m)},pause=ms=>new Promise(r=>setTimeout(r,ms)),normalize=s=>s.normalize('NFKC').replaceAll('×','x').replaceAll('−','-').replace(/[\s_^]+/g,''),index=await(await fetch('jss-review-index.json')).json();index.entries=index.entries.slice(start,end);
 const report={modules:0,pages:0,sections:0,subjects:{},modes:{},curatedPreserved:0},samples={};
 for(const entry of index.entries){const m=await(await fetch('../content/grade'+entry.grade+'/'+entry.folder+'/'+entry.file)).json();if(!m.topics)continue;const subject=ictl.SUBJECTS.find(s=>s.base.includes('/grade'+entry.grade+'/'+entry.folder+'/'));ictl.setSubject(subject);ictl.ctx.mod=m;report.modules++;
  for(const t of m.topics)for(const item of t.items)for(const p of item.pages||[]){if(p.type!=='npad'||p.work)continue;const reference=entry.grade===9&&entry.folder==='pre-technical'&&/1-[123]$/.test(m.id);if(p.ptWalkthrough||p.learningModel||p.story?.beats?.length||reference){report.curatedPreserved++;continue}
   console.log('CARD:'+JSON.stringify({...entry,title:p.title,stage:'render',modules:report.modules,pages:report.pages}));const before=JSON.stringify(p);playLesson(m,{pages:[p]},'Explore a topic',()=>{});const root=document.querySelector('.topic-workspace');assert(root,'No workspace '+entry.folder+'/'+p.title);const units=ictlTopicWorkspace.sections(p);assert(root.querySelectorAll('.tw-outline button').length===units.length,'Missing section');
   for(let i=0;i<units.length;i++){if(i)root.querySelectorAll('.tw-outline button')[i].click();const body=root.querySelector('.sn-copy');assert(body.textContent.trim(),'Blank explanation');const mode=ictlTopicWorkspace.presentation(units[i],p);report.modes[mode.kind]=(report.modes[mode.kind]||0)+1;assert(root.querySelector('.tw-art').children.length,'Empty visual stage');
    if(mode.kind==='gallery'){assert(root.querySelector('.sn-figure img'),'Illustration not rendered');const refs=mode.images.map(x=>x.img);for(const image of root.querySelectorAll('.sn-figure img'))assert(refs.some(ref=>__imgSrc(ref)===image.getAttribute('src')),'Unapproved picture')}
    if(mode.kind==='vocabulary'){const b=root.querySelector('.tw-vocab-detail button');assert(b,'Vocabulary reveal missing');b.click();assert(!root.querySelector('.tw-vocab-detail p').hidden,'Vocabulary reveal failed');const deck=mode.deck;assert(root.querySelectorAll('.tw-vocab-grid button').length===deck.length,'Vocabulary omitted source terms')}
    if(mode.kind==='concept'){const b=root.querySelector('.tw-fact-node');assert(b,'No source idea to inspect');b.click();assert(body.textContent.trim(),'Selecting a point cleared the explanation')}
    report.sections++;
   }
   root.querySelector('.tw-read').click();const raw=document.createElement('div');raw.innerHTML=p.steps.map(s=>s.t).join('\n');window.ictlTypeset?.(raw);for(const step of p.steps){const part=document.createElement('div');part.innerHTML=step.t;window.ictlTypeset?.(part);assert(normalize(root.querySelector('.tw-notes-body').textContent).includes(normalize(part.textContent)),'Full lesson text changed '+entry.folder+'/'+p.title)}root.querySelector('.tw-notes button').click();assert(before===JSON.stringify(p),'Source page mutated');
   const key=entry.grade+'/'+entry.folder;samples[key]??={p,m,subject};report.subjects[key]=(report.subjects[key]||0)+1;report.pages++;await pause(0);
  }
  if(report.modules%100===0)console.log('WORKSPACE:'+JSON.stringify({modules:report.modules,pages:report.pages,sections:report.sections}));
 }
 window.workspaceSamples=samples;const pairs=ictlTopicWorkspace.pairs('<p><b>salut</b> (hi (informal))</p><p>bonsoir (good evening)</p>');assert(pairs[0][1]==='hi (informal)','Nested source meaning was truncated');
 return report;
}
app.whenReady().then(async()=>{
 const win=new BrowserWindow({width:1100,height:740,show:false,webPreferences:{offscreen:true,backgroundThrottling:false}}),run=s=>win.webContents.executeJavaScript(`(async()=>{try{return await eval(${JSON.stringify(s)})}catch(e){return {__error:e.stack}}})()`).then(r=>{if(r?.__error)throw Error(r.__error);return r}),pause=ms=>new Promise(r=>setTimeout(r,ms));
 const report={status:'RUNNING',range};
 const watchdog=setTimeout(()=>{report.status='TIMEOUT';report.lastCard=fs.existsSync(path.join(out,'current-card.json'))?JSON.parse(fs.readFileSync(path.join(out,'current-card.json'),'utf8')):null;fs.writeFileSync(path.join(out,'result.json'),JSON.stringify(report,null,2));console.error(JSON.stringify(report));app.exit(1)},Number(process.env.JSS_AUDIT_TIMEOUT||3600000));
 win.webContents.on('console-message',(...args)=>{const message=typeof args[1]==='number'?args[2]:args[0]?.message;if(message?.startsWith('WORKSPACE:')){console.log(message);fs.writeFileSync(path.join(out,'progress.json'),message.slice(10))}else if(message?.startsWith('CARD:'))fs.writeFileSync(path.join(out,'current-card.json'),message.slice(5))});
 try{
  await win.loadURL('http://localhost:5173/app/index.html?nocover=1');report.audit=await run(`(${audit.toString()})(${range.start},${range.end})`);
  for(const key of ['7/french','8/arabic','8/integrated-science','9/social-studies','7/christian-religious-education']){
   const exists=await run(`Boolean(workspaceSamples[${JSON.stringify(key)}])`);if(!exists)continue;
   await run(`(()=>{const s=workspaceSamples[${JSON.stringify(key)}];ictl.setSubject(s.subject);ictl.ctx.mod=s.m;playLesson(s.m,{pages:[s.p]},'Explore the topic',()=>{})})()`);await pause(500);fs.writeFileSync(path.join(out,key.replace('/','-')+'.png'),(await win.capturePage()).toPNG());
  }report.status='PASS';
 }catch(e){if(report.status==='TIMEOUT')return;report.status='FAIL';report.error=e.stack}
 clearTimeout(watchdog);fs.writeFileSync(path.join(out,'result.json'),JSON.stringify(report,null,2));console.log(JSON.stringify(report));app.exit(report.status==='PASS'?0:1);
});
