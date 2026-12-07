// Run using each release runtime. Runtime compatibility is distinct from OS QA.
const {app,BrowserWindow}=require('electron'),fs=require('fs'),path=require('path');
app.disableHardwareAcceleration();
const root=path.resolve(__dirname,'..'),out=path.join(root,'test_screenshots/release-audit/runtime-'+process.versions.electron);
fs.mkdirSync(out,{recursive:true});
app.setPath('userData',path.join(out,'profile'));
async function smoke(){
 const assert=(condition,message)=>{if(!condition)throw Error(message)},frame=()=>new Promise(r=>setTimeout(r,60));
 const index=await(await fetch('jss-review-index.json')).json(),subjects=new Map(),report={subjects:0,screens:0,images:0,bySubject:{},errors:[],catalogueVersion:index.version};
 const types=['npad','board','revnotes','activity','match','sort','order','solve','scenario','notes','explore','explorer','blocks','cards','drawsteps','hotspot','budget','reveal','locate','opener','profile','oblique','hub','sim','template','tryit','showme','compare'];
 for(const type of types)assert(typeof kinds[type]==='function','Missing screen renderer: '+type);report.screenTypes=types.length;
 const errors=[];window.addEventListener('error',e=>{if(e.error)errors.push(String(e.error.stack||e.message))});window.addEventListener('unhandledrejection',e=>errors.push(String(e.reason?.stack||e.reason)));
 for(const entry of index.entries){const key=entry.grade+'/'+entry.folder;if(!subjects.has(key))subjects.set(key,entry)}
 for(const [key,entry]of subjects){
  console.log('RELEASE:checking '+key);
  const subject=ictl.SUBJECTS.find(s=>s.base.includes('/grade'+entry.grade+'/'+entry.folder+'/'));assert(subject,'Unregistered subject '+key);ictl.setSubject(subject);
  const module=await(await fetch('../content/grade'+key+'/'+entry.file)).json();ictl.ctx.mod=module;
  const pages=(module.topics||[]).flatMap(t=>t.items||[]).flatMap(i=>i.pages||[]),selected=['npad','revnotes','board'].map(type=>pages.find(p=>p.type===type)).filter(Boolean);report.bySubject[key]=[];
  for(const page of selected){
   playLesson(module,{pages:[page]},'Release compatibility',()=>{});await frame();
   const view=document.getElementById('view');assert(view.childElementCount,'Empty '+key+'/'+page.type);
   for(const image of view.querySelectorAll('img[src]')){if(!image.getAttribute('src'))continue;image.loading='eager';let timer;try{await Promise.race([image.decode(),new Promise((_,reject)=>{timer=setTimeout(()=>reject(Error('Image timed out '+key+'/'+page.title+': '+image.src)),15000)})])}catch(e){throw Error(key+'/'+page.title+': '+e.message)}finally{clearTimeout(timer)}assert(image.naturalWidth>0,'Image did not decode '+image.src);report.images++}
   assert(view.getBoundingClientRect().width>0,'Invisible view '+key);report.screens++;report.bySubject[key].push({type:page.type,title:page.title});
  }
  report.subjects++;console.log('RELEASE:'+report.subjects+'/'+subjects.size);
 }
 assert(ictlNorm('^3√27')==='∛27','Cube roots unsupported');assert(typeof structuredClone==='function','Missing structuredClone');assert(CSS.supports('selector(:has(*))'),'Missing :has styling support');assert([1,2].at(-1)===2,'Missing Array.at');
 report.errors=errors;assert(!errors.length,'Runtime errors: '+errors.slice(0,3).join('\n'));return report;
}
app.whenReady().then(async()=>{
 const win=new BrowserWindow({show:false,width:1100,height:740,webPreferences:{offscreen:true,backgroundThrottling:false}}),report={status:'RUNNING',runtime:{...process.versions},host:process.platform,architecture:process.arch,scope:'Representative notes, revision and board screens in every subject; not target-OS certification'};
 win.webContents.on('console-message',(...args)=>{const message=typeof args[1]==='number'?args[2]:args[0]?.message;if(message?.startsWith('RELEASE:'))console.log(message)});
 try{await win.loadURL('http://localhost:5173/app/index.html?nocover=1');report.audit=await win.webContents.executeJavaScript(`(${smoke.toString()})()`);report.status='PASS'}catch(e){report.status='FAIL';report.error=e.stack}
 fs.writeFileSync(path.join(out,'result.json'),JSON.stringify(report,null,2));console.log(JSON.stringify({status:report.status,electron:process.versions.electron,subjects:report.audit?.subjects,screens:report.audit?.screens,error:report.error}));app.exit(report.status==='PASS'?0:1);
});
