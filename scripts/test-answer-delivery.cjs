const {app,BrowserWindow}=require('electron'),fs=require('fs'),path=require('path');
app.disableHardwareAcceleration();const root=path.resolve(__dirname,'..'),out=path.join(root,'test_screenshots/answer-delivery');fs.mkdirSync(out,{recursive:true});app.setPath('userData',path.join(out,'profile-'+process.versions.electron));
async function audit(samplesOnly){
 const assert=(v,m)=>{if(!v)throw Error(m)},pause=()=>new Promise(r=>setTimeout(r,70)),api=ictlAnswerDelivery,normal=s=>api.plain(s).replace(/\s+/g,'');
 await document.fonts.load('bold 30px Kalam');await document.fonts.ready;
 for(const [q,lines,want]of [
  ['Name the three components of Pre-Technical Studies.',['Business Studies, Computer Studies and Technical Studies.'],'direct'],
  ['Say in English: Comment tu t’appelles ?',['What is your name?'],'direct'],
  ['What is a prime number?',['A number with exactly two factors.'],'direct'],
  ['Name four categories of Creative Arts.',['Visual Arts','Music','Drama','Sports'],'direct'],
  ['Calculate the cost of 3 books at KSh 50 each.',['3 × 50 = 150','Total = KSh 150'],'steps'],
  ['Amina has KSh 100 and spends KSh 35. How much remains?',['100 − 35 = 65'],'steps'],
  ['Solve x + y = 4 for x.',['x + y = 4','x = 4 − y'],'steps'],
  ['Explain how to construct an angle bisector.',['Draw an arc.','Draw crossing arcs.','Join their intersection to the vertex.'],'steps'],
  ['Describe how to wash your hands.',['Wet the hands.','Apply soap.','Rinse and dry.'],'steps']
 ])assert(api.mode({steps:[{t:'<div class="wk-q"><span>'+q+'</span></div>'}],work:{steps:lines.map(line=>({line})),answer:lines.at(-1)}})===want,'Wrong delivery for '+q);
 const index=await(await fetch('jss-review-index.json')).json(),entries=samplesOnly?index.entries.filter((e,i,a)=>a.findIndex(x=>x.grade===e.grade&&x.folder===e.folder)===i):index.entries,modules=new Map();let cursor=0;
 await Promise.all(Array.from({length:8},async()=>{while(cursor<entries.length){const e=entries[cursor++];modules.set(e,await(await fetch('../content/grade'+e.grade+'/'+e.folder+'/'+e.file)).json());}}));
 const report={modules:entries.length,work:0,direct:0,steps:0,boardsChanged:0,revisionsChanged:0,legacyWorked:0,bySubject:{},screens:0},samples=new Map();
 for(const e of entries){const m=modules.get(e),subject=ictl.SUBJECTS.find(s=>s.base.includes('/grade'+e.grade+'/'+e.folder+'/'));assert(subject,'No subject '+e.folder);ictl.setSubject(subject);ictl.ctx.mod=m;
  for(const t of m.topics||[])for(const item of t.items||[])for(const p of item.pages||[]){const original=JSON.stringify(p),ctx=ictlJssNotes.context(p);
   if(p.work){const mode=api.mode(p);report.work++;report[mode]++;const key=e.grade+'/'+e.folder;report.bySubject[key]??={direct:0,steps:0};report.bySubject[key][mode]++;
    const story=ictlJssNotes.make(p),text=story.beats.map(b=>b.html||b.caption).join('');assert(normal(text).includes(normal(p.work.answer)),'Answer lost '+key+' '+p.title);
    if(mode==='direct')assert(!story.beats.some(b=>/^Step \d+/.test(b.title)),'Factual answer still has steps '+key);
    if(mode==='steps')assert(p.story?.beats?.length&&story===p.story||story.beats.some(b=>/^Step \d+/.test(b.title))||!p.work.steps.length,'Working removed '+key+' '+e.file+' '+p.title);
    const sample=key+'/'+mode+'/'+(p.ptWalkthrough?'pt':p.learningModel?'model':'plain');if(!samples.has(sample))samples.set(sample,{p,m,subject,e});
   }else if(p.worked)report.legacyWorked++;
   if(p.type==='board'){
    const shown=api.board(p,ctx);if(shown!==p){report.boardsChanged++;const refs=new Set(shown.beats.flatMap(b=>b.ops.filter(o=>o.o==='im').map(o=>o.src)));for(const b of p.beats)for(const o of b.ops)if(o.o==='im')assert(refs.has(o.src),'Drawing image omitted '+e.file);
     const g=document.createElement('canvas').getContext('2d');for(const b of shown.beats)if(b.answerFor){assert(!/^(?:Step|Hatua)\s*\d/.test(b.say),'Answer still numbered as a step');for(const o of b.ops)if(o.o==='w'){g.font=`bold ${o.s}px "Kalam","Chalkboard SE","Segoe Print","Microsoft YaHei","Noto Sans SC","PingFang SC",cursive`;assert(o.x+g.measureText(o.t).width<=1281,'Answer board text overflow '+e.file);}}
    }
   }
   if(p.type==='revnotes'){const shown=ictlJssNotes.filterRevision(p);for(const s of shown.sections||[])for(const b of s.b||[])if(b.answerDelivery==='direct'){report.revisionsChanged++;assert(!b.steps.length,'Revision retains fake steps');}}
   assert(JSON.stringify(p)===original,'Source mutated '+e.file+' '+p.title);
  }
 }
 window.answerSamples=[...samples.values()];
 for(const s of answerSamples){ictl.setSubject(s.subject);ictl.ctx.mod=s.m;playLesson(s.m,{pages:[s.p]},'Answer delivery regression',()=>{});await pause();const scene=document.querySelector('.scene');assert(scene,'No answer scene');
  if(api.mode(s.p)==='direct'){
   assert(!scene.querySelector('.gp-points'),'Factual answer routed into checklist');
   const button=[...scene.querySelectorAll('button')].find(b=>b.textContent==='Try it');if(button){button.click();const tab=[...scene.querySelectorAll('.sn-practice-tabs button')].find(b=>b.textContent==='Answer');assert(tab,'Missing direct-answer tab');tab.click();assert(!scene.querySelector('.sn-practice-working'),'Factual answer still requires step reveals');const reveal=[...scene.querySelectorAll('button')].find(b=>b.textContent==='Show answer');assert(reveal,'No answer reveal');reveal.click();assert(normal(scene.querySelector('.sn-practice-body').innerHTML).includes(normal(s.p.work.answer)),'Revealed answer missing');}
  }
  report.screens++;
 }
 return report;
}
app.whenReady().then(async()=>{const w=new BrowserWindow({show:false,width:1100,height:740,webPreferences:{offscreen:true,backgroundThrottling:false}}),report={status:'RUNNING',runtime:process.versions.electron};try{await w.loadURL('http://localhost:5173/app/index.html?nocover=1');report.audit=await w.webContents.executeJavaScript(`(${audit.toString()})(${process.argv.includes('--samples-only')})`);report.status='PASS';}catch(e){report.status='FAIL';report.error=e.stack;}fs.writeFileSync(path.join(out,'result-'+process.versions.electron+'.json'),JSON.stringify(report,null,2));console.log(JSON.stringify(report));app.exit(report.status==='PASS'?0:1);});
