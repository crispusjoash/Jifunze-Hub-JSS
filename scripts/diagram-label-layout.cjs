// Resolve label overlaps using the renderer's font metrics and original anchors.
const {spawnSync}=require('child_process'),path=require('path');
const key=(text,size=14,bold=true)=>JSON.stringify([String(text),size,!!bold]);
function makeLayout(){
 let metrics={},requests=new Map(),labels=[],textBoxes=[],collecting=true,last=[];
 const request=(text,size=14,bold=true)=>requests.set(key(text,size,bold),[String(text),size,!!bold]);
 function metric(text,size=14,bold=true){const exact=metrics[key(text,size,bold)];if(exact)return exact;const widths=[...String(text)].map(c=>metrics[key(c,size,bold)]?.[0]??size*.65);return [widths.reduce((a,b)=>a+b,0),-size*.85,size*.25]}
 const box=(x,y,text,anchor='middle',size=15,bold=true)=>{const [width,top,bottom]=metric(text,size,bold),left=x-(anchor==='middle'?width/2:anchor==='end'?width:0);return {left,right:left+width,top:y+top,bottom:y+bottom,text}}
 function text(x,y,s,anchor,size,bold){if(!String(s).trim())return;if(collecting){request(s,size,bold);for(const c of String(s))request(c,size,bold)}else textBoxes.push(box(x,y,s,anchor,size,bold))}
 function label(px,py,tx,ty,value,side){const id=labels.length,text=String(value);labels.push({id,px,py,tx,ty,text,side});if(collecting){const words=text.split(/\s+/);for(let i=0;i<words.length;i++)for(let j=i+1;j<=words.length;j++)request(words.slice(i,j).join(' '));for(const c of text)request(c)}return `<!--lb:${id}-->`}
 function reset(){labels=[];textBoxes=[];last=[]}
 function prepare(){const result=spawnSync(process.env.PYTHON||'python',[path.join(__dirname,'measure-diagram-text.py')],{input:JSON.stringify([...requests.values()]),encoding:'utf8',maxBuffer:30*1024*1024,windowsHide:true});if(result.status!==0)throw Error('Font measurement failed: '+result.stderr);metrics=JSON.parse(result.stdout);collecting=false}
 const overlap=(a,b,pad=3)=>a.left<b.right+pad&&a.right>b.left-pad&&a.top<b.bottom+pad&&a.bottom>b.top-pad;
 function resolve(renderText,line){
  const replacements=[],placed=[];
  for(const label of labels){let {tx,ty,side,text}=label;if(side==='r'&&tx<150){side='l';tx=36}else if(side==='l'&&tx>250){side='r';tx=Math.max(tx,330)}
   let maxWidth=Math.min(170,metric(text)[0]);if(side==='r')tx=Math.min(tx,490-maxWidth);else tx=Math.max(tx,-93+maxWidth);
   maxWidth=Math.max(70,Math.min(170,side==='r'?490-tx:tx+93));const words=text.split(/\s+/),lines=[''];
   for(const word of words){const test=(lines.at(-1)+' '+word).trim();if(lines.at(-1)&&metric(test)[0]>maxWidth)lines.push(word);else lines[lines.length-1]=test}
   const anchor=side==='r'?'start':'end',x=side==='r'?tx+5:tx-5,lineHeight=17,build=y=>{const boxes=lines.map((text,i)=>box(x,y+5+i*lineHeight,text,anchor,14,true));return {left:Math.min(...boxes.map(b=>b.left)),right:Math.max(...boxes.map(b=>b.right)),top:Math.min(...boxes.map(b=>b.top)),bottom:Math.max(...boxes.map(b=>b.bottom)),text,boxes}};
   let best=null;
   for(let delta=0;delta<=288;delta+=3){for(const sign of delta?[1,-1]:[1]){const y=ty+delta*sign,b=build(y);if(b.left< -99||b.right>496||b.top<4||b.bottom>297)continue;const conflicts=[...textBoxes,...placed].filter(other=>overlap(b,other));const score=conflicts.length*10000+delta;if(!best||score<best.score)best={y,b,conflicts,score};if(!conflicts.length)break}if(best&&!best.conflicts.length)break}
   if(!best){const y=Math.max(18,Math.min(280-(lines.length-1)*lineHeight,ty));best={y,b:build(y),conflicts:[],score:0}}
   placed.push(best.b);last.push({...label,x,y:best.y,lines,bounds:best.b,shift:best.y-ty,conflicts:best.conflicts.map(x=>x.text)});
   replacements[label.id]=line(label.px,label.py,tx,best.y+Math.max(0,(lines.length-1)*lineHeight/2),1.6)+`<circle cx="${label.px}" cy="${label.py}" r="2.6" fill="#000"/>`+lines.map((text,i)=>renderText(x,best.y+5+i*lineHeight,text,anchor,14,true).replace('<text ','<text stroke="#fff" stroke-width="2.5" paint-order="stroke" stroke-linejoin="round" ')).join('');
  }
  return s=>s.replace(/<!--lb:(\d+)-->/g,(_,n)=>replacements[Number(n)]||'');
 }
 return {text,label,reset,prepare,resolve,get collecting(){return collecting},get report(){return last.map(({bounds,...r})=>({...r,bounds:{left:bounds.left,right:bounds.right,top:bounds.top,bottom:bounds.bottom}}))}};
}
module.exports=makeLayout;
