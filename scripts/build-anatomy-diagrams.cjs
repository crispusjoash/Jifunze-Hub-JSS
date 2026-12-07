// Redraw all organism/body figures with readable callouts and explicit targets.
const fs=require('fs'),path=require('path'),sharp=require('E:/JifunzeHub/tools/svgr/node_modules/sharp');
const root=path.join(__dirname,'..'),out=path.join(root,'art/diagrams/anatomy');fs.mkdirSync(out,{recursive:true});
const esc=s=>String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/"/g,'&quot;');
const P=(d,f='#fff',w=3)=>`<path d="${d}" fill="${f}" stroke="#344459" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>`,O=(d,w=3)=>P(d,'none',w);
const C=(x,y,r,f='#fff',w=3)=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${f}" stroke="#344459" stroke-width="${w}"/>`;
const E=(x,y,rx,ry,f='#fff',w=3,rot=0)=>`<ellipse cx="${x}" cy="${y}" rx="${rx}" ry="${ry}" fill="${f}" stroke="#344459" stroke-width="${w}" transform="rotate(${rot} ${x} ${y})"/>`;
const R=(x,y,w,h,rx=0,f='#fff',sw=3)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${rx}" fill="${f}" stroke="#344459" stroke-width="${sw}"/>`;
const LN=(x,y,u,v,w=3)=>O(`M${x} ${y} L${u} ${v}`,w),PG=(pts,f='#fff',w=3)=>`<polygon points="${pts}" fill="${f}" stroke="#344459" stroke-width="${w}"/>`;
let labels=[];const T=(x,y,s,a='middle',z=15)=>`<text x="${x}" y="${y}" text-anchor="${a}" font-size="${z}" font-family="Arial" fill="#26374b">${esc(s)}</text>`;
const ARR=(x,y,u,v,w=2)=>{const a=Math.atan2(v-y,u-x),size=9;return LN(x,y,u,v,w)+PG(`${u},${v} ${u-size*Math.cos(a-.45)},${v-size*Math.sin(a-.45)} ${u-size*Math.cos(a+.45)},${v-size*Math.sin(a+.45)}`,'#344459',0)};
const h={P,O,C,E,R,LN,PG,T,ARR,DASH:d=>O(d).replace('fill="none"','fill="none" stroke-dasharray="6 4"'),LB:(px,py,tx,ty,text,side)=>{labels.push({px,py,text,side});return ''}};
const categories=['c1_body','c2_life','c9_more'].flatMap(n=>require('./linedraw/'+n+'.js')(h));
const wanted=new Set(['heart','lungs','kidney','digestive','brain','eye','ear','skin','tooth','skeleton','female_repro','male_repro','blood_vessels','flower','seed_bean','leaf_section','roots','plant_cell','animal_cell','insect','fish','frog','bird_hen','goat_cow','human_body','life_cycle_frog_butterfly','circulation','neuron']);
const custom=require('./anatomy-models.cjs')(h),sw=require('./linedraw/sw.js');
for(const [key,title,rx]of [['amoeba','An amoeba','amoeba'],['bacterium','A bacterium (simplified)','bacterium|bacteria'],['plant_cell_detail','Plant cell: schematic detail','plant cell'],['animal_cell_detail','Animal cell: schematic detail','animal cell'],['onion_cell','An onion epidermal cell','onion']]){categories.push({key,title,rx,draw:()=>({layers:[],labels:[]})});wanted.add(key);}
const manifest={version:1,note:'Simplified curriculum schematics; not to scale. Arrow endpoints are named drawing coordinates.',sources:['https://openstax.org/books/biology-2e/pages/4-3-eukaryotic-cells','https://openstax.org/books/biology-2e/pages/30-4-leaves','https://openstax.org/books/biology-2e/pages/32-1-reproductive-development-and-structure','https://openstax.org/books/anatomy-and-physiology-2e/pages/19-1-heart-anatomy','https://openstax.org/books/anatomy-and-physiology-2e/pages/25-3-gross-anatomy-of-the-kidney','https://openstax.org/books/anatomy-and-physiology-2e/pages/14-1-sensory-perception'],diagrams:{}};
const labelMetrics={};
function prepareLabelMetrics(all){
 const requests=new Map();for(const l of all){const words=l.text.split(/\s+/);for(let i=0;i<words.length;i++)for(let j=i+1;j<=words.length;j++){const text=words.slice(i,j).join(' '),key=JSON.stringify([text,28,true]);if(!labelMetrics[key])requests.set(key,[text,28,true]);}}
 if(!requests.size)return;
 const result=require('child_process').spawnSync(process.env.PYTHON||'python',[path.join(__dirname,'measure-diagram-text.py')],{input:JSON.stringify([...requests.values()]),encoding:'utf8',windowsHide:true});
 if(result.status!==0)throw Error('Anatomy font measurement failed: '+result.stderr);
 Object.assign(labelMetrics,JSON.parse(result.stdout));
}
function wrap(s,max=205){const lines=[''];for(const w of s.split(/\s+/)){const text=(lines.at(-1)+' '+w).trim(),width=labelMetrics[JSON.stringify([text,28,true])]?.[0];if(width===undefined)throw Error('Unmeasured anatomy label: '+text);if(lines.at(-1)&&width>max)lines.push(w);else lines[lines.length-1]=text;}return lines;}
function svg(title,layers,all,key){
 prepareLabelMetrics(all);
 // Separate label banks never overlap the illustration. Sort by target height
 // to prevent the leader crossings caused by narration order.
 const selected=all.map((l,i)=>({...l,id:i,side:l.px<200?'l':'r'}));
 const calls=[],report=[];
 for(const side of ['l','r']){
  const bank=selected.filter(l=>l.side===side).sort((a,b)=>a.py-b.py);
  // Keep callouts close to their real target heights. Filling the whole bank
  // spread two labels to opposite corners (for example head and neck), making
  // a neck leader unnecessarily cross the arm and torso.
  const halves=bank.map(l=>(wrap(l.text).length-1)*16),ys=bank.map((l,i)=>Math.max(132+halves[i],Math.min(602-halves[i],65+l.py*1.65)));
  for(let i=1;i<ys.length;i++)ys[i]=Math.max(ys[i],ys[i-1]+45+halves[i-1]+halves[i]);
  if(ys.length){ys[ys.length-1]=Math.min(ys.at(-1),602-halves.at(-1));for(let i=ys.length-2;i>=0;i--)ys[i]=Math.min(ys[i],ys[i+1]-45-halves[i]-halves[i+1]);}
  if(ys.some((y,i)=>y<132+halves[i]-.01))throw Error('Callout bank needs more room: '+key+' '+side);
  bank.forEach((l,i)=>{const y=ys[i],x=side==='l'?24:960,edge=side==='l'?251:949,px=270+l.px*1.65,py=65+l.py*1.65,lines=wrap(l.text),base=y-(lines.length-1)*16;
   calls.push(`<g class="anatomy-callout" data-part="${esc(l.text)}"><path d="M${edge} ${y} L${side==='l'?280:920} ${y} L${px} ${py}" fill="none" stroke="#344459" stroke-width="2.5" marker-end="url(#tip)"/>${lines.map((t,j)=>`<text x="${x}" y="${base+j*32}" font-family="Arial,sans-serif" font-size="28" font-weight="600" fill="#203448">${esc(t)}</text>`).join('')}</g>`);
   report.push({text:l.text,target:[px,py],label:[x,base],lines});
  });
 }
 return {xml:`<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="907" viewBox="0 0 1200 680" role="img" aria-labelledby="title desc"><title id="title">${esc(title)}</title><desc id="desc">${esc(all.map(l=>l.text).join(', '))}. Simplified diagram, not to scale.</desc><defs><marker id="tip" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10Z" fill="#344459"/></marker></defs><rect width="1200" height="680" rx="20" fill="white"/><text x="600" y="42" text-anchor="middle" font-size="32" font-family="Arial" font-weight="700" fill="#203448">${esc(title)}</text><g transform="translate(270 65) scale(1.65)">${layers.join('')}</g>${calls.join('')}<text x="600" y="656" text-anchor="middle" font-size="20" font-family="Arial" fill="#63768a">Simplified diagram · not to scale</text></svg>`,report};
}
const selectedKeys=process.env.ANATOMY_KEYS?new Set(process.env.ANATOMY_KEYS.split(',')):null;
if(selectedKeys&&fs.existsSync(path.join(root,'art/anatomy-diagrams.json')))manifest.diagrams=JSON.parse(fs.readFileSync(path.join(root,'art/anatomy-diagrams.json'),'utf8')).diagrams;
(async()=>{
 const pending=[];
 for(const d of categories.filter(d=>wanted.has(d.key)&&(!selectedKeys||selectedKeys.has(d.key)))){
  labels=[];const old=d.draw(t=>t,h),m=custom[d.key]||{layers:old.layers,labels};
  // Correct misleading original targets, even for retained outline figures.
  const corrections={digestive:{Stomach:[216,141],Liver:[146,116]},neuron:{'Cell body':[70,150],Axon:[191,150],'Myelin sheath':[268,140]},insect:{Antennae:[68,78.5]},human_body:{Stomach:[200,180]}};
  for(const l of m.labels){const at=corrections[d.key]?.[l.text];if(at)[l.px,l.py]=at;if(d.key==='human_body'&&l.text==='Stomach')l.text='Abdomen';}
  if(!m.labels.length)continue;
  const title=d.key==='life_cycle_frog_butterfly'?'Life cycle of a butterfly':d.key==='male_repro'?'Male reproductive system (side view)':d.title;
  const variants=[['',title,m.labels]];
  const swExtra={'Seed coat (testa)':sw['Seed coat'],'Plumule':sw['Plumule (shoot)'],'Radicle':sw['Radicle (root)'],'Abdomen':sw['Stomach'],'Filament':'Filamenti','Ovule':'Ovuli'};
  if(d.sw)variants.push(['_sw',d.sw_title||title,m.labels.map(l=>({...l,text:sw[l.text]||swExtra[l.text]||l.text}))]);
  for(const [suffix,t,ls]of variants){const view=svg(t,m.layers,ls,d.key),name=d.key+suffix;const target=path.join(root,'art/web/cut/ld_'+name+'.png');const bytes=await sharp(Buffer.from(view.xml)).flatten({background:'#fff'}).png().toBuffer();pending.push({name,key:d.key,suffix,target,xml:view.xml,bytes});
   // Previously these assets progressively cropped away labels and organs.
   // Drawing lessons retain the entire figure as a faithful copy reference.
   manifest.diagrams['ld_'+name]={key:d.key,title:t,src:'../art/diagrams/anatomy/'+name+'.svg',illustration:m.layers.join(''),labels:view.report,custom:!!custom[d.key]};
  }
 }
 // Validate and render every selected diagram before replacing any assets.
 // A crowded label bank therefore fails without leaving a partial rebuild.
 for(const job of pending){fs.writeFileSync(path.join(out,job.name+'.svg'),job.xml);const temporary=job.target+'.new';fs.writeFileSync(temporary,job.bytes);fs.renameSync(temporary,job.target);for(let i=1;i<=4;i++){const dest=path.join(root,'art/web/cut/ld_'+job.key+'_s'+i+job.suffix+'.png');if(fs.existsSync(dest))fs.copyFileSync(job.target,dest);}}
 // Alternate cell assets must not retain the older, mispointed membrane label.
 for(const k of ['plant_cell','animal_cell'])if(!selectedKeys||selectedKeys.has(k))fs.copyFileSync(path.join(root,'art/web/cut/ld_'+k+'.png'),path.join(root,'art/web/cut/x_d_'+k+'.png'));
 fs.writeFileSync(path.join(root,'art/anatomy-diagrams.json'),JSON.stringify(manifest,null,2));
 fs.writeFileSync(path.join(root,'app/anatomy-data.js'),'window.ictlAnatomyData='+JSON.stringify(manifest)+';\n');
 console.log(JSON.stringify({diagrams:Object.keys(manifest.diagrams).length,parts:Object.values(manifest.diagrams).reduce((n,d)=>n+d.labels.length,0)}));
})().catch(e=>{console.error(e);process.exitCode=1});
