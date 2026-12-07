const {app,BrowserWindow}=require('electron'),fs=require('fs'),path=require('path');app.disableHardwareAcceleration();
const out=path.resolve(__dirname,'../test_screenshots/picture-context');fs.mkdirSync(out,{recursive:true});app.setPath('userData',path.join(out,'progress-profile-'+process.versions.electron));
async function check(){
 const assert=(v,m)=>{if(!v)throw Error(m)},backup=progress.get();
 try{
  const index=await(await fetch('jss-review-index.json')).json(),math=index.entries.find(e=>e.grade===9&&e.folder==='mathematics'&&e.file.startsWith('4-4-'));
  async function load(grade,folder,file){ictl.setSubject(ictl.SUBJECTS.find(s=>s.base.includes(`/grade${grade}/${folder}/`)));const map=await loadMap(),sub=map.strands.flatMap(s=>s.subStrands).find(s=>s.file===file);assert(sub,'Fixture missing from curriculum map');await openModule(sub);return ictl.ctx.mod;}
  const a=await load(8,'social-studies','4-4-historical-sites-and-monuments-in-africa.json'),b=await load(9,'mathematics',math.file);
  assert(a.id===b.id,'Real shared-ID regression fixture changed');assert(ictlJssVisuals.progressScopes[a.id].length>1,'Missing legacy collision registry');
  store.set('progress',{});
  const subject=(grade,folder)=>ictl.SUBJECTS.find(s=>s.base.includes(`/grade${grade}/${folder}/`));
  function prepare(mod,grade,folder){ictl.setSubject(subject(grade,folder));ictl.ctx.mod=mod;ictl.ctx.topic=null;ictl.ctx.group=null;return mod.topics[0];}
  let ta=prepare(a,8,'social-studies');const qa=ta.items.find(i=>i.type==='quiz'),keyA=itemKey(a,ta,qa),legacyKey=a.id+':'+itemSuffix(ta,qa);store.set('progress',{[legacyKey]:{done:true,score:12}});assert(ictlJssVisuals.progressScopes[a.id].includes(progressIdentity(a)),'Registry does not match the loaded curriculum identity');assert(!progressEntry(a,itemSuffix(ta,qa)),'Ambiguous legacy result leaked into subject A');
  function complete(mod,topic,quiz){
   runItem(mod,topic,{...quiz,questions:[structuredClone(quiz.questions[0])]});document.getElementById('next').click();const options=[...document.querySelectorAll('.opt')];quiz.questions[0].options.forEach((o,i)=>{if(o.correct)options[i].click()});document.querySelector('.submit button').click();document.getElementById('next').click();document.getElementById('next').click();
  }
  complete(a,ta,qa);assert(progress.get()[keyA]?.score===100,'Completion was not saved under the scoped key');
  const tb=prepare(b,9,'mathematics'),qb=tb.items.find(i=>i.type==='quiz'),keyB=itemKey(b,tb,qb);assert(itemSuffix(ta,qa)===itemSuffix(tb,qb),'Fixture no longer demonstrates the original collision');assert(keyA!==keyB,'Different subjects share a saved key');assert(!progressEntry(b,itemSuffix(tb,qb)),'Subject A marked subject B complete');
  ictl.ctx.topic=tb.id;moduleMap(b);const leaf=document.querySelector(`[data-i="${tb.id}/${qb.id}"]`);assert(leaf&&!leaf.classList.contains('done'),'Wrong completion badge in subject B');
  complete(b,tb,qb);assert(progress.get()[keyB]?.score===100&&progress.get()[keyA]?.score===100,'Saving B overwrote A');
  const unique=Object.entries(ictlJssVisuals.progressScopes).find(([,v])=>v.length===1),[scope,unit]=unique[1][0].split(':'),uniqueSubject=ictl.SUBJECTS.find(s=>s.base.includes('/'+scope+'/'));assert(uniqueSubject,'Unique legacy scope is not registered');
  ictl.setSubject(uniqueSubject);const old={[unique[0]+':assessment']:{done:true,score:75}};assert(progressEntry({id:unique[0],sub:{id:unit}},'assessment',old)?.score===75,'Unambiguous old progress disappeared');
  assert(progress.get()[legacyKey]?.score===12,'Original legacy record was deleted');
  return {realCollision:a.id,distinctKeys:[keyA,keyB],ambiguousIds:Object.values(ictlJssVisuals.progressScopes).filter(v=>v.length>1).length,legacyPreserved:true};
 }finally{store.set('progress',backup);}
}
app.whenReady().then(async()=>{const w=new BrowserWindow({show:false,width:1100,height:740,webPreferences:{offscreen:true,backgroundThrottling:false}}),report={status:'RUNNING',runtime:process.versions.electron};try{await w.loadURL('http://localhost:5173/app/index.html?nocover=1');report.checks=await w.webContents.executeJavaScript(`(${check.toString()})()`);report.status='PASS';}catch(e){report.status='FAIL';report.error=e.stack;}fs.writeFileSync(path.join(out,'progress-'+process.versions.electron+'.json'),JSON.stringify(report,null,2));console.log(JSON.stringify(report));app.exit(report.status==='PASS'?0:1)});
