// Contact sheets of the actual asset resolver, including generated SVG assets.
const {app,BrowserWindow}=require('electron'),fs=require('fs'),path=require('path');
app.disableHardwareAcceleration();
const out=path.resolve(__dirname,'../test_screenshots/picture-context');fs.mkdirSync(out,{recursive:true});
app.setPath('userData',path.join(out,'profile'));
const inventory=JSON.parse(fs.readFileSync(path.resolve(__dirname,'../test_screenshots/release-repairs/picture-inventory.json'),'utf8'));
const refs=[...new Set(inventory.filter(x=>x.visible).map(x=>x.ref))].sort();
async function sheet(refs){
 const host=document.createElement('div');host.style='position:fixed;inset:0;background:white;z-index:2147483647';document.body.append(host);
 const root=host.attachShadow({mode:'open'});root.innerHTML='<style>*{box-sizing:border-box}.grid{display:grid;grid-template-columns:repeat(5,1fr);gap:8px;padding:10px;font:12px Arial;color:#111}.cell{height:185px;border:1px solid #aaa;padding:5px}.cell img{display:block;width:100%;height:140px;object-fit:contain}.name{overflow-wrap:anywhere;font-weight:bold}.label{font-size:11px}</style><div class="grid"></div>';
 const grid=root.querySelector('.grid'),errors=[];
 for(const ref of refs){const cell=document.createElement('div');cell.className='cell';const img=document.createElement('img');img.src=__imgSrc(ref);const name=document.createElement('div');name.className='name';name.textContent=ref;const label=document.createElement('div');label.className='label';label.textContent=ictlJssVisuals.assets[ref]?.label||'';cell.append(img,name,label);grid.append(cell);try{await img.decode()}catch(e){errors.push(ref)}}
 await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));return errors;
}
app.whenReady().then(async()=>{const w=new BrowserWindow({width:1350,height:840,useContentSize:true,show:false,webPreferences:{offscreen:true,backgroundThrottling:false}}),errors=[];try{
 await w.loadURL('http://localhost:5173/app/index.html?nocover=1');
 for(let start=0;start<refs.length;start+=20){errors.push(...await w.webContents.executeJavaScript(`(${sheet.toString()})(${JSON.stringify(refs.slice(start,start+20))})`));await new Promise(r=>setTimeout(r,150));fs.writeFileSync(path.join(out,`sheet-${String(start/20+1).padStart(2,'0')}.png`),(await w.capturePage()).toPNG());}
 fs.writeFileSync(path.join(out,'sheets.json'),JSON.stringify({refs,errors},null,2));console.log(JSON.stringify({assets:refs.length,errors}));app.exit(errors.length?1:0);
}catch(e){fs.writeFileSync(path.join(out,'error.txt'),e.stack);app.exit(1)}});
