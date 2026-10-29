const {app,BrowserWindow}=require('electron');const fs=require('fs');const path=require('path');
const src=process.argv[process.argv.length-2], out=process.argv[process.argv.length-1];
app.disableHardwareAcceleration();
let i=0,w;app.on('window-all-closed',()=>{});app.whenReady().then(async()=>{
 for(const f of fs.readdirSync(src).filter(f=>/\.svg$/i.test(f))){
  try{w=new BrowserWindow({show:false,width:1400,height:1400,transparent:true,frame:false,webPreferences:{offscreen:false}});
  const p=path.join(src,f).split(path.sep).join('/');
  const html='<html><body style="margin:0;background:transparent"><img id=i src="file:///'+encodeURI(p)+'" style="width:1400px;display:block"></body></html>';
  const tf=path.join(out,'_t'+(i++)+'.html');fs.writeFileSync(tf,html);
  await w.loadURL('file:///'+encodeURI(tf.split(path.sep).join('/')));
  await new Promise(r=>setTimeout(r,2000));
  const h=await w.webContents.executeJavaScript('document.getElementById("i").getBoundingClientRect().height');
  w.setContentSize(1400,Math.ceil(h)||1400);
  await new Promise(r=>setTimeout(r,800));
  const img=await w.webContents.capturePage();
  fs.writeFileSync(path.join(out,f.replace(/\.svg$/i,'.png')),img.toPNG());
  console.log('ok',f,h);w.destroy();w=null;await new Promise(r=>setTimeout(r,500));}catch(e){console.log('fail',f,e.message)}
 }
 app.quit();
});
