// Export production visibility and captions for contextual review; no learner data.
const {app,BrowserWindow}=require('electron'),fs=require('fs'),path=require('path');
const out=path.resolve(__dirname,'../test_screenshots/release-repairs');fs.mkdirSync(out,{recursive:true});
app.setPath('userData',path.join(out,'image-review-profile'));
app.disableHardwareAcceleration();
function csv(text){
 const rows=[];let row=[],cell='',quoted=false;
 for(let i=0;i<text.length;i++){const c=text[i];if(c==='"'){if(quoted&&text[i+1]==='"'){cell+='"';i++;}else quoted=!quoted;}
 else if(c===','&&!quoted){row.push(cell);cell='';}else if(c==='\n'&&!quoted){row.push(cell.replace(/\r$/,''));rows.push(row);row=[];cell='';}else cell+=c;}
 if(cell||row.length){row.push(cell.replace(/\r$/,''));rows.push(row);}const keys=rows.shift();return rows.filter(r=>r.length===keys.length).map(r=>Object.fromEntries(keys.map((k,i)=>[k,r[i]])));
}
async function scan(candidates){
 const index=await(await fetch('jss-review-index.json')).json(),records=[];
 const refs=value=>{const found=new Set();function walk(v){if(Array.isArray(v))v.forEach(walk);else if(v&&typeof v==='object')for(const [k,x]of Object.entries(v)){if(['img','src','pic','diagram'].includes(k)&&typeof x==='string')found.add(x);else if(x&&typeof x==='object')walk(x)}}walk(value);return found};
 const clean=value=>{const d=document.createElement('div');d.innerHTML=value||'';return d.textContent.replace(/\s+/g,' ').trim()};
 for(const entry of index.entries){
  const rel=`content/grade${entry.grade}/${entry.folder}/${entry.file}`,wanted=candidates.filter(c=>c.file===rel);if(!wanted.length)continue;
  const mod=await(await fetch(`../content/grade${entry.grade}/${entry.folder}/${entry.file}`)).json();
  ictl.setSubject(ictl.SUBJECTS.find(s=>s.base.includes(`/grade${entry.grade}/${entry.folder}/`)));ictl.ctx.mod=mod;
  for(const topic of mod.topics)for(const item of topic.items)for(const [pi,p]of(item.pages||[]).entries()){
   const uses=wanted.filter(c=>c['topic id']===topic.id&&c['page title']===p.title&&c['page type']===p.type);if(!uses.length)continue;
   let shown=p.ptWalkthrough||p.learningModel?{}:p.type==='board'?ictlJssNotes.filterBoard(p):p.type==='revnotes'?ictlJssNotes.filterRevision(p):p.type==='npad'?ictlJssNotes.make(p):p;
   if(p.type==='npad'&&!p.work&&!p.ptWalkthrough&&!p.learningModel&&ictlTopicWorkspace)shown=ictlTopicWorkspace.sections(p).flatMap(u=>{const mode=ictlTopicWorkspace.presentation(u,p);return mode.kind==='gallery'?mode.images:[]});
   const visible=refs(shown);
   for(const c of uses){const ref=c['picture key'];records.push({...entry,topic:topic.id,title:p.title,type:p.type,page:pi+1,ref,present:refs(p).has(ref),visible:visible.has(ref),label:ictlJssVisuals.assets[ref]?.label,caption:clean((p.steps||[]).map(s=>s.t).join(' ')||(p.beats||[]).map(b=>b.say).join(' ')||JSON.stringify(p.sections||[]))});}
  }
 }
 return records;
}
app.whenReady().then(async()=>{const w=new BrowserWindow({show:false,webPreferences:{offscreen:true,backgroundThrottling:false}});try{
 await w.loadURL('http://localhost:5173/app/index.html?nocover=1');
 const candidates=csv(fs.readFileSync(path.resolve(__dirname,'../docs/PICTURE-REVIEW-CANDIDATES.csv'),'utf8').replace(/^\uFEFF/,''));
 const records=await w.webContents.executeJavaScript(`(${scan.toString()})(${JSON.stringify(candidates)})`);
 fs.writeFileSync(path.join(out,'picture-inventory.json'),JSON.stringify(records));console.log('Inventoried',records.length,'images');app.exit(0);
}catch(e){fs.writeFileSync(path.join(out,'picture-inventory-error.txt'),e.stack);console.error(e.stack);app.exit(1)}});
