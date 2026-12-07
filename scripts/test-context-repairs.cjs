const {app,BrowserWindow}=require('electron'),fs=require('fs'),path=require('path');app.disableHardwareAcceleration();
const root=path.resolve(__dirname,'..'),out=path.join(root,'test_screenshots/picture-context');fs.mkdirSync(out,{recursive:true});app.setPath('userData',path.join(out,'context-test-profile'));
const baseline=JSON.parse(fs.readFileSync(path.join(root,'art/picture-context-baseline.json'),'utf8')).items,groups=JSON.parse(fs.readFileSync(path.join(root,'art/picture-context-decisions.json'),'utf8')).groups;
const records=groups.flatMap(g=>g.cases.map(n=>({...baseline['PC'+String(n).padStart(4,'0')],case:n,replacement:g.replace||null})));
async function check(records){
 const assert=(v,m)=>{if(!v)throw Error(m)},refs=value=>{const out=new Set();function walk(v){if(Array.isArray(v))v.forEach(walk);else if(v&&typeof v==='object')for(const [k,x]of Object.entries(v)){if(['img','src','pic','diagram'].includes(k)&&typeof x==='string')out.add(x);else if(x&&typeof x==='object')walk(x)}}walk(value);return out},cache=new Map(),results=[];
 await document.fonts.ready;
 for(const r of records){const url=`../content/grade${r.grade}/${r.folder}/${r.file}`;if(!cache.has(url))cache.set(url,await(await fetch(url)).json());const m=cache.get(url),topic=m.topics.find(t=>t.id===r.topic);
  ictl.setSubject(ictl.SUBJECTS.find(s=>s.base.includes(`/grade${r.grade}/${r.folder}/`)));ictl.ctx.mod=m;
  const pages=topic.items.flatMap(i=>i.pages||[]).filter(p=>p.title===r.title&&p.type===r.type);assert(pages.length,'Missing reviewed page '+r.case);
  for(const p of pages){const original=JSON.stringify(p);assert(!refs(p).has(r.ref),'Stale source image '+r.case);
   let shown=p.ptWalkthrough||p.learningModel?{}:p.type==='board'?ictlJssNotes.filterBoard(p):p.type==='revnotes'?ictlJssNotes.filterRevision(p):p.type==='npad'?ictlJssNotes.make(p):p;
   if(p.type==='npad'&&!p.work&&!p.ptWalkthrough&&!p.learningModel)shown=ictlTopicWorkspace.sections(p).flatMap(unit=>{const mode=ictlTopicWorkspace.presentation(unit,p);return mode.kind==='gallery'?mode.images:mode});
   assert(!refs(shown).has(r.ref),'Stale learner image '+r.case);assert(JSON.stringify(p)===original,'Presentation mutated source '+r.case);
   results.push({case:r.case,sourceFixed:true,replacementShown:r.replacement?refs(shown).has(r.replacement):null});
  }
 }
 const replacements=[...new Set(records.map(r=>r.replacement).filter(Boolean))];
 for(const ref of replacements){const img=new Image();img.src=__imgSrc(ref);await img.decode();assert(img.naturalWidth>0,'Missing replacement '+ref)}
 for(const [ref,bad,good]of [['x_states','She states the speech topic','Matter can be solid, liquid or gas'],['x_states','People show solidarity','Physical states of matter'],['x_bed','Plant crops in garden beds','The bedroom has a bed for sleeping'],['x_periodic','The elements of weather','Chemical elements in the periodic table'],['x_periodic','Human anatomy','Atoms and protons'],['x_stick','Grow sugarcane in the field','An elderly person uses a walking stick'],['x_cell','An electrical cell supplies energy','An animal cell has a nucleus']]){
  const ctx={deny:[],folder:'english',mod:{title:'Lesson'},topic:{title:'Learning'}};assert(!ictlJssNotes.allowed(ref,bad,ctx,{trusted:[ref]}),'Ambiguous word bypassed review '+ref);assert(ictlJssNotes.allowed(ref,good,ctx,{trusted:[ref]}),'Correct context excluded '+ref);
 }
 const french=records.find(r=>r.grade===7&&r.folder==='french');
 ictl.setSubject(ictl.SUBJECTS.find(s=>s.base.includes('/grade7/french/')));ictl.ctx.mod=cache.get(`../content/grade7/french/${french.file}`);
 const vocabularyPage={type:'npad',title:'Words to learn',steps:[],reviewedPictures:['x_mouth']},unit={title:'Words to learn',html:'<p>bonjour (hello)</p><p>salut (hi)</p>',visuals:[{kind:'gallery',items:[{img:'x_mouth'}]}],teaching:[]};
 assert(ictlTopicWorkspace.presentation(unit,vocabularyPage).kind==='vocabulary','Reviewed image displaced interactive vocabulary');
 return {cases:records.length,replacementsDecoded:replacements.length,results};
}
app.whenReady().then(async()=>{const w=new BrowserWindow({show:false,width:1100,height:740,webPreferences:{offscreen:true,backgroundThrottling:false}}),report={status:'RUNNING'};try{await w.loadURL('http://localhost:5173/app/index.html?nocover=1');report.checks=await w.webContents.executeJavaScript(`(${check.toString()})(${JSON.stringify(records)})`);report.status='PASS';}catch(e){report.status='FAIL';report.error=e.stack;}fs.writeFileSync(path.join(out,'context-regressions.json'),JSON.stringify(report,null,2));console.log(JSON.stringify({status:report.status,cases:report.checks?.cases,images:report.checks?.replacementsDecoded,error:report.error}));app.exit(report.status==='PASS'?0:1)});
