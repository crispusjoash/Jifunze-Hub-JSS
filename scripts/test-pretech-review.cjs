const {app,BrowserWindow}=require('electron'),fs=require('fs'),path=require('path');
app.disableHardwareAcceleration();
app.whenReady().then(async()=>{
 const win=new BrowserWindow({show:false,width:1250,height:850,webPreferences:{preload:path.join(__dirname,'pretech-review-preload.cjs'),contextIsolation:false,sandbox:false,offscreen:true,backgroundThrottling:false}});
 const run=code=>win.webContents.executeJavaScript(code),pause=ms=>new Promise(r=>setTimeout(r,ms));
 const result={status:'RUNNING'};
 try{
  await win.loadURL('http://localhost:5173/app/jss-image-review.html');
  for(let i=0;i<120;i++){const s=await run(`({ready:!!window.jssReview,message:document.getElementById('progress').textContent})`);if(s.message.startsWith('Review could not load'))throw Error(s.message);if(s.ready)break;await pause(500)}
  const models=process.env.JSS_REVIEW_MODE==='models',prefix=models?'model:lesson:':'model:pretech:',expected=models?54:81;
  result.cards=await run(`(()=>{if(!window.jssReview)throw Error('Gallery timeout');const r=jssReview.records.filter(r=>r.ref.startsWith(${JSON.stringify(prefix)}));if(r.length!==${expected})throw Error('Expected ${expected} diagrams, got '+r.length);document.getElementById('search').value=${JSON.stringify(prefix)};document.getElementById('search').dispatchEvent(new Event('input'));return r.length})()`);
  await pause(800);
  await run(`(()=>{const img=document.querySelector('.thumb img');if(!img?.complete||!img.naturalWidth)throw Error('Diagram thumbnail failed');document.querySelector('.thumb').click()})()`);
  await pause(500);
  await run(`(()=>{const img=document.getElementById('detail-image');if(!img.naturalWidth)throw Error('Full diagram failed');document.querySelector('#occurrences article button').click()})()`);
  await pause(800);
  await run(`(()=>{if(!document.getElementById('engine').contentWindow.document.querySelector(${JSON.stringify(models?'.model-lesson':'.pt-lesson')}))throw Error('Wrong lesson renderer in preview')})()`);
  fs.writeFileSync(path.join(__dirname,'../test_screenshots/'+(models?'lesson-models':'pretech-strand1')+'/review-preview.png'),(await win.capturePage()).toPNG());
  result.status='PASS';
 }catch(e){result.status='FAIL';result.error=e.stack}
 fs.writeFileSync(path.join(__dirname,'../test_screenshots/'+(process.env.JSS_REVIEW_MODE==='models'?'lesson-models':'pretech-strand1')+'/review-result.json'),JSON.stringify(result,null,2));console.log(JSON.stringify(result));app.exit(result.status==='PASS'?0:1);
});
