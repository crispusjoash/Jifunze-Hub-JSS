const {app,BrowserWindow}=require('electron'),fs=require('fs'),path=require('path');app.disableHardwareAcceleration();const out=path.join(__dirname,'../test_screenshots/anatomy');fs.mkdirSync(out,{recursive:true});
async function check(){
 const assert=(v,m)=>{if(!v)throw Error(m)},pause=()=>new Promise(r=>setTimeout(r,100)),data=ictlAnatomyData;let figures=0,labels=0;const issues=[];
 // Measure label glyphs and arrows in real 440px and 360px panels, rather than
 // judging only a 1600px export. Report actual collisions and clipped labels.
 const host=document.createElement('div');host.style.cssText='position:fixed;left:0;top:0;width:440px;height:340px;background:white;z-index:999';document.body.append(host);
 for(const [ref,d]of Object.entries(data.diagrams))for(const width of [440,360]){
  host.style.width=width+'px';host.replaceChildren(ictlAnatomy.figure({kind:'anatomy',src:d.src},width,340));const figure=host.firstChild;figure.style.height='330px';await pause();const svg=host.querySelector('svg'),r=svg.getBoundingClientRect(),vb=svg.viewBox.baseVal,scale=r.width/vb.width;assert(svg.querySelectorAll('path[marker-end]').length===d.labels.length,'Missing arrow '+ref);const words=[...svg.querySelectorAll('text[data-part]')];
  const expected=new Set(d.labels.map(l=>l.text));for(const name of expected)assert(words.some(w=>w.dataset.part===name),'Lost part label '+ref+' '+name);
  const boxes=words.map(w=>{const b=w.getBBox();return {text:w.textContent,part:w.dataset.part,x:b.x,y:b.y,right:b.x+b.width,bottom:b.y+b.height}});
  for(const box of boxes)if(box.x<0||box.right>vb.width+.5||box.y<0||box.bottom>vb.height+.5)issues.push({ref,width,type:'clipped',...box});
  for(let i=0;i<boxes.length;i++)for(let j=i+1;j<boxes.length;j++){const a=boxes[i],b=boxes[j];if(a.x<b.right&&a.right>b.x&&a.y<b.bottom-1&&a.bottom>b.y+1)issues.push({ref,width,type:'overlap',labels:[a.text,b.text]});}
  assert(15*scale>=14,'Label font too small '+ref+' '+width);labels+=d.labels.length;figures++;
 }
 host.remove();assert(!issues.length,JSON.stringify(issues.slice(0,10)));
 const module=await(await fetch('../content/grade8/integrated-science/2-1-the-cell.json')).json();ictl.setSubject(ictl.SUBJECTS.find(s=>s.base.includes('/grade8/integrated-science/')));ictl.ctx.mod=module;const p=module.topics.flatMap(t=>t.items).flatMap(i=>i.pages||[]).find(p=>p.type==='npad'&&p.title==='An animal cell');assert(p,'Animal cell card missing');
 const selected=text=>ictlAnatomy.forUnit({title:text,html:text,visuals:[],teaching:[]},p).map(d=>d.key);assert(!selected('Parts of a flower: ovary, anther, stigma').includes('female_repro'),'Human ovary appeared in a flower lesson');assert(!selected('Leaf section: epidermis and palisade mesophyll').includes('skin'),'Human skin appeared in a leaf lesson');assert(!selected('An insect has a trachea').includes('lungs'),'Human lungs appeared in an insect lesson');assert(selected('Female reproductive system: uterus and ovaries').includes('female_repro'),'Human reproductive figure excluded');
 const process={kind:'boardfig',caption:'Osmosis through a selectively permeable membrane',ops:[{o:'ln',a:[1,1],b:[2,2]}]};assert(ictlAnatomy.forUnit({title:'Osmosis in plant cells',html:'Water moves into plant cells.',visuals:[],teaching:[process]},p).includes(process),'Anatomy replaced a required process diagram');
 playLesson(module,{pages:[p]},'Cell structures',()=>{});await pause();assert(document.querySelector('.anatomy-responsive'),'Improved figure not used by real cell lesson');
 return {figures,labels,issues};
}
app.whenReady().then(async()=>{const w=new BrowserWindow({show:false,width:1100,height:800,webPreferences:{offscreen:true,backgroundThrottling:false}}),report={status:'RUNNING'};try{await w.loadURL('http://localhost:5173/app/index.html?nocover=1');report.checks=await w.webContents.executeJavaScript(`(${check.toString()})()`);report.status='PASS';await new Promise(r=>setTimeout(r,700));fs.writeFileSync(path.join(out,'cell-lesson.png'),(await w.capturePage()).toPNG());}catch(e){report.status='FAIL';report.error=e.stack}fs.writeFileSync(path.join(out,'result.json'),JSON.stringify(report,null,2));console.log(JSON.stringify(report));app.exit(report.status==='PASS'?0:1)});
