// Exercise authored choices through the actual learner quiz, including scoring.
const {app,BrowserWindow}=require('electron'),fs=require('fs'),path=require('path');
app.disableHardwareAcceleration();
const root=path.resolve(__dirname,'..'),out=path.join(root,'test_screenshots/release-repairs');
const questions=[];
for(const grade of [7,8,9])for(const folder of fs.readdirSync(path.join(root,'content',`grade${grade}`))){
 const dir=path.join(root,'content',`grade${grade}`,folder);if(folder.startsWith('_')||!fs.statSync(dir).isDirectory())continue;
 for(const file of fs.readdirSync(dir).filter(f=>/^\d+-\d+-.*\.json$/.test(f))){
  const m=JSON.parse(fs.readFileSync(path.join(dir,file),'utf8'));
  const qs=[...(m.assessment?.questions||[]),...m.topics.flatMap(t=>t.items.filter(i=>i.type==='quiz').flatMap(i=>i.questions||[]))];
  for(const q of qs)if(q.optionReview)questions.push({grade,folder,file,q});
 }
}
async function check(records){
 await document.fonts.ready;let checked=0;const errors=[];
 for(const {grade,folder,file,q}of records){
  const source=JSON.stringify(q);ictl.setSubject(ictl.SUBJECTS.find(s=>s.base.includes(`/grade${grade}/${folder}/`)));
  const mod={id:'option-regression',outcomes:[],topics:[]};ictl.ctx.mod=mod;
  playQuiz(mod,{questions:[q]},'Choice review',()=>{});document.getElementById('next').click();
  const options=[...document.querySelectorAll('.opt')];
  const right=q.options.flatMap((o,i)=>o.correct?[i]:[]);
  if(options.length!==4||right.length!==1)throw Error('Invalid choices '+q.optionReview);
  for(const opt of options){const r=opt.getBoundingClientRect();if(opt.scrollWidth>opt.clientWidth+1||opt.scrollHeight>opt.clientHeight+1||r.right>document.documentElement.clientWidth+1)errors.push({id:q.optionReview,file,problem:'Choice clipped'});}
  options[right[0]].click();document.querySelector('.submit button').click();
  if(!options[right[0]].classList.contains('right')||options.some(o=>o.classList.contains('wrong')))throw Error('Correct choice rejected '+q.optionReview);
  document.getElementById('next').click();if(document.querySelector('.big')?.textContent!=='1 / 1')throw Error('Wrong result '+q.optionReview);
  if(JSON.stringify(q)!==source)throw Error('Quiz mutated authored question');checked++;
 }
 return {checked,errors};
}
app.whenReady().then(async()=>{const w=new BrowserWindow({width:1100,height:740,show:false,webPreferences:{offscreen:true,backgroundThrottling:false}}),report={status:'RUNNING',sizes:[]};try{
 await w.loadURL('http://localhost:5173/app/index.html?nocover=1');
 for(const [width,height]of [[1100,740],[800,600]]){w.setContentSize(width,height);const result=await w.webContents.executeJavaScript(`(${check.toString()})(${JSON.stringify(questions)})`);report.sizes.push({width,height,...result});}
 report.status=report.sizes.some(s=>s.errors.length)?'FAIL':'PASS';
}catch(e){report.status='FAIL';report.error=e.stack;}
fs.mkdirSync(out,{recursive:true});fs.writeFileSync(path.join(out,'reviewed-options.json'),JSON.stringify(report,null,2));console.log(JSON.stringify(report));app.exit(report.status==='PASS'?0:1);});
