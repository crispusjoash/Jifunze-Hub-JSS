const {app,BrowserWindow}=require('electron'),fs=require('fs'),path=require('path');
const out=path.join(__dirname,'../test_screenshots/visual-promises');fs.mkdirSync(out,{recursive:true});
app.disableHardwareAcceleration();
async function audit(){
 const index=await(await fetch('jss-review-index.json')).json(),modules=new Map();let cursor=0;
 await Promise.all(Array.from({length:12},async()=>{while(cursor<index.entries.length){const e=index.entries[cursor++];modules.set(e,await(await fetch(`../content/grade${e.grade}/${e.folder}/${e.file}`)).json())}}));
 const report={modules:0,pages:0,boards:0,candidates:[],restoredDrawings:0,modelPages:0};
 const promise=/\b(?:this|the following|shown|finished|above|below)\s+(?:labelled\s+|finished\s+)?(?:diagram|drawing|picture|illustration|graph|chart|map)|copy (?:this (?:diagram|drawing)|the (?:diagram|drawing))|copy it (?:into|in) your (?:exercise )?book|as shown|look at (?:this|the) (?:diagram|drawing|picture)|observe (?:this|the) (?:diagram|drawing|picture)/i;
 const procedure=/\b(?:draw|sketch|construct|plot|demonstrat)(?:s|ing|ion|e)?\b/i;
 const diagram=o=>o.o==='im'||['ci','pg','ov','bx','nl','ax','mat','bar','poly','path','circle','rect','arc'].includes(o.o)||(o.o==='ln'&&Math.abs((o.a?.[1]||0)-(o.b?.[1]||0))>10);
 for(const e of index.entries){const m=modules.get(e);if(!m.topics)continue;report.modules++;if(report.modules%100===0)console.log('AUDIT:'+JSON.stringify({modules:report.modules,pages:report.pages,candidates:report.candidates.length}));ictl.setSubject(ictl.SUBJECTS.find(s=>s.base.includes(`/grade${e.grade}/${e.folder}/`)));ictl.ctx.mod=m;
 for(const [ti,t]of m.topics.entries())for(const [ii,item]of t.items.entries())for(const [pi,p]of(item.pages||[]).entries()){
 report.pages++;const base={...e,ti,ii,pi,topic:t.title,item:item.title||item.id,title:p.title,type:p.type};
 // Authored model renderers replace the legacy board/notes drawing operations.
 if(p.learningModel||p.learningModels?.length){report.modelPages++;if(p.type==='board')report.boards++;continue;}
 if(p.type==='board'){
 report.boards++;const filtered=ictlJssNotes.filterBoard(p);let visible=false;
 for(const [bi,b]of filtered.beats.entries()){if(b.clear)visible=false;if(b.ops.some(diagram))visible=true;
 const caption=b.full||b.say||'';
 if(promise.test(caption)&&!visible)report.candidates.push({...base,beat:bi,reason:'visual-reference-without-visual',text:caption});
 }
 if(procedure.test(p.title||'')&&!filtered.beats.some(b=>b.ops.some(diagram)))report.candidates.push({...base,reason:'drawing-or-demonstration-without-visual',text:filtered.beats.map(b=>b.say||'').join(' ').slice(0,700)});
 const originals=p.beats.flatMap(b=>b.ops.filter(o=>o.o==='im'&&/^ld_/.test(o.src))),shown=filtered.beats.flatMap(b=>b.ops.filter(o=>o.o==='im'));
 for(const o of originals)if(!shown.some(s=>s.src===o.src))report.candidates.push({...base,reason:'authored-line-drawing-removed',ref:o.src,text:p.beats.map(b=>b.say||'').join(' ').slice(0,400)});
 }else if(p.type==='npad'&&!p.ptWalkthrough&&promise.test(JSON.stringify(p.steps||[]))){const story=ictlJssNotes.make(p);for(const [bi,b]of story.beats.entries())if(promise.test(b.caption)&&['none','concept','pairs','tiles'].includes(b.visual.kind))report.candidates.push({...base,beat:bi,reason:'notes-visual-reference-without-illustration',text:b.caption});}
 else if(p.type==='revnotes'){const filtered=ictlJssNotes.filterRevision(p);for(const [si,s]of(filtered.sections||[]).entries())for(const [bi,b]of(s.b||[]).entries()){const copy=JSON.stringify(b);if(promise.test(copy)&&!b.img&&!b.imgs?.length&&!['fig','dia'].includes(b.k)&&!(s.b||[]).some(b=>['fig','dia','lab'].includes(b.k)||b.img))report.candidates.push({...base,section:si,block:bi,reason:'revision-visual-reference-needs-review',text:copy.slice(0,700)});}}
 }
 }
 report.counts={};for(const c of report.candidates)report.counts[c.reason]=(report.counts[c.reason]||0)+1;return report;
}
app.whenReady().then(async()=>{const win=new BrowserWindow({show:false,webPreferences:{backgroundThrottling:false}});win.webContents.on('console-message',(_event,_level,message)=>{if(message.startsWith('AUDIT:')){fs.writeFileSync(path.join(out,'progress.json'),message.slice(6));console.log(message)}});try{await win.loadURL('http://localhost:5173/app/index.html?nocover=1');const report=await win.webContents.executeJavaScript(`(${audit.toString()})()`);fs.writeFileSync(path.join(out,'audit.json'),JSON.stringify(report,null,2));console.log(JSON.stringify({modules:report.modules,pages:report.pages,boards:report.boards,counts:report.counts}));app.exit(0)}catch(e){console.error(e);app.exit(1)}});
