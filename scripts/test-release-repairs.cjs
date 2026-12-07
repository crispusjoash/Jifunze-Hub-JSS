const {app,BrowserWindow}=require('electron'),fs=require('fs'),path=require('path');app.disableHardwareAcceleration();
const out=path.resolve(__dirname,'../test_screenshots/release-repairs');fs.mkdirSync(out,{recursive:true});
async function check(){
 const assert=(v,m)=>{if(!v)throw Error(m)},report={radicals:0,labelledFigures:0,orders:0,mathsModules:0,picturePolicies:0};
 for(const [ref,bad,good]of [['x_hospital2','The origin of Earth','A mission hospital provides medical care'],['x_agree','Agree on peaceful conflict resolution','Check subject and verb agreement'],['x_cas_windowcard','Make a stencil motif','Make a window card']]){
  const ctx={deny:[],folder:'english',mod:{title:'Lesson'},topic:{title:'Learning'}};assert(ictlJssVisuals.assets[ref].requiredContext,'Missing picture contract '+ref);assert(!ictlJssNotes.allowed(ref,bad,ctx,{trusted:[ref]}),'Weak word overlap accepted '+ref);assert(ictlJssNotes.allowed(ref,good,ctx,{trusted:[ref]}),'Valid context rejected '+ref);report.picturePolicies++;
 }
 const index=await(await fetch('jss-review-index.json')).json(),load=async e=>await(await fetch(`../content/grade${e.grade}/${e.folder}/${e.file}`)).json(),subject=e=>ictl.setSubject(ictl.SUBJECTS.find(s=>s.base.includes(`/grade${e.grade}/${e.folder}/`)));
 for(const expression of ['√(121/169)','√(9/16) = √9 ÷ √16','∛(27/64)','√\\f{121|169} + 3/4','√(121/169) + ∛(27/64) + x^2']){
  const node=document.createElement('div');node.textContent=expression;ictlTypeset(node);assert(node.querySelector('.msq .mov .mfr'),'Fraction missing inside radical: '+expression);assert(!node.textContent.includes('\\f{'),'Raw fraction marker leaked');assert(node.querySelectorAll('.msq').length===(expression.match(/[√∛]/g)||[]).length,'Radical or following term lost');if(expression.includes('x^2'))assert(node.querySelector('sup'),'Recursion lost following power');report.radicals++;
 }
 for(const entry of index.entries.filter(e=>e.grade===9&&e.folder==='pre-technical'&&/^4-[123]-/.test(e.file))){
  const m=await load(entry);subject(entry);ictl.ctx.mod=m;
  for(const t of m.topics)for(const item of t.items)for(const p of item.pages||[]){if(p.type!=='revnotes')continue;const original=JSON.stringify(p),filtered=ictlJssNotes.filterRevision(p),before=p.sections.flatMap(s=>s.b||[]).filter(b=>b.k==='lab'),after=filtered.sections.flatMap(s=>s.b||[]).filter(b=>b.k==='lab');assert(before.length===after.length,'Labelled figure lost');for(let i=0;i<before.length;i++){assert(after[i].img===before[i].img,'Labelled image stripped: '+before[i].cap);report.labelledFigures++}assert(JSON.stringify(p)===original,'Revision filter mutated source');if(!before.length)continue;
   playLesson(m,{pages:[p]},'Labelled diagrams',()=>{});for(const image of document.querySelectorAll('.rv-lab img')){await image.decode();assert(image.naturalWidth>0,'Blank labelled image '+image.src)}
  }
 }
 const musical=[];
 for(const entry of index.entries.filter(e=>e.folder.startsWith('creative-arts'))){const m=await load(entry);for(const t of m.topics)for(const item of t.items)for(const p of item.pages||[])if(p.type==='order'&&new Set(p.items).size<p.items.length)musical.push(p)}
 for(const p of [...musical,{type:'order',prompt:'Repeated labels',items:['C','D','E','C']}]){
  const view=document.getElementById('view');view.replaceChildren();let unlocked=false,record;
  kinds.order(p,view,{record:x=>record=x,unlock:()=>unlocked=true});
  for(const label of p.items){const available=[...view.querySelectorAll('.chip:not(.done)')].filter(n=>n.textContent===label);assert(available.length,'Order item unavailable '+label);available.at(-1).click()}
  assert(unlocked&&record===true,'Identical-label permutation rejected: '+p.prompt);report.orders++;
 }
 for(const entry of index.entries.filter(e=>[7,8].includes(e.grade)&&e.folder==='mathematics')){
  const m=await load(entry),valid=new Set(m.outcomes.map(o=>o.id));assert(m.assessment.questions.every(q=>valid.has(q.outcome)),'Missing assessment outcome '+entry.file);subject(entry);ictl.ctx.mod=m;
  const used=[...new Set(m.assessment.questions.map(q=>q.outcome))],questions=used.map(id=>({q:'Check outcome '+id,outcome:id,options:[{text:'Incorrect test choice',correct:false},{text:'Correct test choice',correct:true}]}));
  playAssessment(m,{questions},'Assessment regression',()=>{});document.getElementById('next').click();
  for(const q of questions){const option=[...document.querySelectorAll('.opt')].find(n=>n.textContent.includes('Incorrect test choice'));assert(option,'Assessment option missing');option.click();const submit=[...document.querySelectorAll('button')].find(n=>n.textContent.trim()==='SUBMIT');assert(submit&&!submit.disabled,'Assessment cannot submit');submit.click()}
  const rows=document.querySelectorAll('.lv tr');assert(rows.length===used.length+1,'Empty/incomplete outcome results '+entry.file);assert(document.querySelector('.result').textContent.includes('Revisit'),'Missing revisit advice '+entry.file);report.mathsModules++;
 }
 return report;
}
app.whenReady().then(async()=>{const win=new BrowserWindow({show:false,width:1100,height:740,webPreferences:{offscreen:true,backgroundThrottling:false}}),report={status:'RUNNING'};try{await win.loadURL('http://localhost:5173/app/index.html?nocover=1');report.checks=await win.webContents.executeJavaScript(`(${check.toString()})()`);report.status='PASS'}catch(e){report.status='FAIL';report.error=e.stack}fs.writeFileSync(path.join(out,'result.json'),JSON.stringify(report,null,2));console.log(JSON.stringify(report));app.exit(report.status==='PASS'?0:1)});
