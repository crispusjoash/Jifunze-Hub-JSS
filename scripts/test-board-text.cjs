const {app,BrowserWindow}=require('electron'),fs=require('fs'),path=require('path');app.disableHardwareAcceleration();
const root=path.resolve(__dirname,'..'),out=path.join(root,'test_screenshots/release-repairs');fs.mkdirSync(out,{recursive:true});
const index=JSON.parse(fs.readFileSync(path.join(root,'app/jss-review-index.json'),'utf8')),lines=[];
for(const entry of index.entries){const m=JSON.parse(fs.readFileSync(path.join(root,`content/grade${entry.grade}/${entry.folder}/${entry.file}`),'utf8'));for(const t of m.topics||[])for(const item of t.items)for(const p of item.pages||[])if(p.type==='board')for(const [beat,b]of p.beats.entries())for(const op of b.ops||[])if(op.o==='w')lines.push({op,grade:entry.grade,folder:entry.folder,file:entry.file,topic:t.id,page:p.title,beat})}
async function measure(lines){
 await document.fonts.load('bold 30px Kalam');await document.fonts.ready;
 const ctx=document.createElement('canvas').getContext('2d'),FONT='"Kalam","Chalkboard SE","Segoe Print","Microsoft YaHei","Noto Sans SC","PingFang SC",cursive',issues=[];let max=0;
 const width=(text,size)=>{ctx.font=`bold ${size}px ${FONT}`;return ctx.measureText(text).width};
 for(const record of lines){const o=record.op,s=o.s||40,text=ictlNorm(String(o.t));let total=0,i=0,normal='';const flush=()=>{total+=width(normal,s);normal=''};
  while(i<text.length){const ch=text[i];if(ch==='\\'&&text[i+1]==='f'&&text[i+2]==='{'){const end=text.indexOf('}',i);if(end<0){normal+=text.slice(i);break}const [a,b='']=text.slice(i+3,end).split('|');flush();total+=Math.max(width(a,s*.8),width(b,s*.8))+10;i=end+1}
   else if((ch==='^'||ch==='_')&&i>0&&/[A-Za-z0-9)\]}]/.test(text[i-1])&&/[\dA-Za-z{−-]/.test(text[i+1]||'')){flush();let body;if(text[i+1]==='{'){const end=text.indexOf('}',i);if(end<0){normal+=text.slice(i);break}body=text.slice(i+2,end);i=end+1}else{body=text[i+1];i+=2}total+=width(body,s*.62)}else{normal+=ch;i++}}
  flush();const left=o.k==='center'?o.x-total/2:o.k==='right'?o.x-total:o.x,right=left+total;max=Math.max(max,right);
  if(left<-.5||right>1280.5)issues.push({...record,left,right,width:total});
 }
 return {lines:lines.length,maxRight:max,issues};
}
app.whenReady().then(async()=>{const win=new BrowserWindow({show:false,webPreferences:{offscreen:true,backgroundThrottling:false}}),report={status:'RUNNING'};try{await win.loadURL('http://localhost:5173/app/index.html?nocover=1');report.bounds=await win.webContents.executeJavaScript(`(${measure.toString()})(${JSON.stringify(lines)})`);report.status=report.bounds.issues.length?'FAIL':'PASS'}catch(e){report.status='FAIL';report.error=e.stack}fs.writeFileSync(path.join(out,'board-bounds.json'),JSON.stringify(report,null,2));console.log(JSON.stringify({status:report.status,lines:report.bounds?.lines,issues:report.bounds?.issues.length,error:report.error}));app.exit(report.status==='PASS'?0:1)});
