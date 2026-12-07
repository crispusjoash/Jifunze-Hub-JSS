// Select only named organism structures taught in this section. Generic words
// such as 'body', 'cell' or 'organ' do not select a random anatomy picture.
(function(){
let sequence=0;const data=window.ictlAnatomyData,plain=s=>String(s||'').replace(/<[^>]*>/g,' ').replace(/\s+/g,' ');
const concepts={heart:/\b(?:human heart|right atrium|left ventricle|four chambers)\b/i,lungs:/\b(?:lungs|bronchioles|trachea)\b/i,kidney:/\b(?:kidney|renal pelvis|renal cortex)\b/i,digestive:/\b(?:digestive system|alimentary canal)\b/i,brain:/\b(?:human brain|cerebrum|cerebellum)\b/i,eye:/\b(?:human eye|parts of the eye|structure of the eye|retina)\b/i,ear:/\b(?:human ear|parts of the ear|cochlea)\b/i,skin:/\b(?:layers of the skin|epidermis|dermis)\b/i,tooth:/\b(?:parts of a tooth|structure of a tooth|dentine|pulp cavity)\b/i,skeleton:/\b(?:human skeleton|rib cage|femur)\b/i,female_repro:/\b(?:female reproductive|ovaries|ovary|uterus|oviduct)\b/i,male_repro:/\b(?:male reproductive|testis|testes|scrotum|sperm duct)\b/i,flower:/\b(?:parts of a flower|structure of a flower|anther|stigma|sepal)\b/i,seed_bean:/\b(?:bean seed|cotyledon|plumule|radicle)\b/i,leaf_section:/\b(?:section (?:through|of) a leaf|palisade|spongy mesophyll|stomata|guard cells)\b/i,roots:/\b(?:tap root|fibrous root|root system)\b/i,plant_cell:/\bplant cell(?:s)?\b/i,animal_cell:/\banimal cell(?:s)?\b/i,insect:/\b(?:parts of an insect|grasshopper|thorax)\b/i,fish:/\b(?:parts of a fish|dorsal fin|gill cover)\b/i,neuron:/\b(?:neurone|neuron|axon|dendrite)\b/i};
function fromRef(ref){const k=String(ref||'').replace(/^x_d_/,'ld_').replace(/_s\d+(?=_sw$|$)/,'');return data.diagrams[k];}
concepts.amoeba=/\bamoeba(?:e|s)?\b/i;concepts.bacterium=/\b(?:bacterium|bacteria)\b/i;
concepts.male_repro=/\b(?:male reproductive|testis|testes|scrotum|sperm duct|vas deferens|prostate|penis)\b/i;
concepts.female_repro=/\b(?:female reproductive|ovaries|ovary|uterus|oviduct|cervix|vagina)\b/i;
function match(text){return Object.entries(concepts).filter(([,rx])=>rx.test(plain(text))).map(([k])=>data.diagrams['ld_'+k]).filter(Boolean);}
const structure=d=>({kind:'anatomy',key:d.key,caption:d.title,src:d.src,parts:d.labels.map(l=>l.text),source:'curriculum-anatomy'});
function relevantToUnit(value,unit,page){
 const d=typeof value==='string'?fromRef(value):(value?.illustration?value:data.diagrams['ld_'+value?.key]);if(!d)return true;
 const text=plain(unit.title+' '+unit.html),key=d.key.replace(/_detail$/,''),folder=ictlJssNotes.context(page).folder;
 const plant=/\b(?:plant|flower|petal|palisade|mesophyll|pollen|ovule|stamen|carpel|stigma|seed|fruit)\b/i.test(text);
 if(key==='female_repro'&&plant&&!/female reproductive|human ovar|woman|women|girl|menstrua/i.test(text))return false;
 if(folder==='kiswahili'&&/sehemu|muundo|viungo|mchoro|chora/i.test(text))return true;
 if(key==='insect'&&!/(?:thorax|antennae|compound eye|exoskeleton|(?:parts|structure|anatomy|features|label(?:led|s)?).{0,35}(?:insect|grasshopper)|(?:insect|grasshopper).{0,35}(?:parts|structure|anatomy|features|label))/i.test(text))return false;
 if(key==='lungs'&&!/trachea|bronch(?:us|i)|bronchioles|diaphragm|respiratory system|(?:parts|structure).{0,25}lungs/i.test(text))return false;
 if(key==='plant_cell'&&/roughage|dietary fib(?:re|er)/i.test(text)&&!/chloroplast|vacuole|cytoplasm|nucleus|membrane/i.test(text))return false;
 if(key==='skin'&&!/\bskin\b|hair follicle/i.test(text))return false;
 if(['amoeba','bacterium'].includes(key)&&!/structur|unicellular|pseudopod|vacuole/i.test(text))return false;
 // Pictures assigned to a whole page must not leak into an unrelated section:
 // a male-system gallery item cannot override a section about the uterus.
 if(!['male_repro','female_repro','plant_cell','animal_cell'].includes(key))return true;
 const rx=concepts[key];if(!rx||rx.test(text))return true;
 if(['plant_cell','animal_cell'].includes(key)&&/cell membrane|nucleus|cytoplasm|mitochondri|ribosome/i.test(text))return true;
 if(key==='plant_cell'&&/cell wall|chloroplast|vacuole/i.test(text))return true;
 if(key==='animal_cell'&&/\banimals?\b/i.test(text)&&/\bcells?\b/i.test(text))return true;
 return folder==='kiswahili'&&/sehemu|muundo|viungo|mchoro|chora/i.test(text);
}
function forUnit(unit,page){
 const folder=ictlJssNotes.context(page).folder;
 if(!/^(?:integrated-science|agriculture-nutrition|kiswahili|creative-arts|creative-arts-sports)$/.test(folder))return [];
 const text=plain(unit.title+' '+unit.html),relevant=d=>relevantToUnit(d,unit,page);
 const refs=(unit.visuals||[]).filter(v=>v.kind==='gallery').flatMap(v=>v.items||[]).map(i=>fromRef(i.img)).filter(Boolean).filter(relevant);
 const named=match(text).filter(relevant),chosen=[...refs,...named].filter((d,i,a)=>a.findIndex(v=>v.key===d.key)===i);
 // Existing concrete table data keeps its place. Only schematic figures are
 // replaced by the clearer labelled figure, within the same right panel.
 const retained=(unit.teaching||[]).filter(d=>d.kind==='table'||d.kind==='boardfig'&&!fromOps(d.ops,d.caption));
 return chosen.length?[...retained,...chosen.map(d=>{if(d.key==='plant_cell'&&/onion/i.test(text))return structure(data.diagrams.ld_onion_cell);if(['plant_cell','animal_cell'].includes(d.key)&&/mitochondri|ribosome/i.test(text))return structure(data.diagrams['ld_'+d.key+'_detail']);return structure(d)})]:[];
}
function fromOps(ops,caption){const im=(ops||[]).find(o=>o.o==='im'&&fromRef(o.src));if(im)return structure(fromRef(im.src));const named=match(caption);return named.length===1?structure(named[0]):null;}
function figure(shown,width=440,height=300){
 const d=Object.values(data.diagrams).find(d=>d.src===shown.src),f=document.createElement('figure');f.className='teaching-figure anatomy-figure';
 if(!d)return f;
 const markerId='anatomy-tip-'+(++sequence),ns='http://www.w3.org/2000/svg',S=(tag,attrs={},text)=>{const n=document.createElementNS(ns,tag);for(const [k,v]of Object.entries(attrs))n.setAttribute(k,v);if(text!==undefined)n.textContent=text;return n},svg=S('svg',{class:'anatomy-responsive',role:'img','aria-label':d.title+': '+d.labels.map(l=>l.text).join(', ')}),caption=document.createElement('figcaption');caption.textContent=d.title;f.append(svg,caption);
 const metrics=document.createElement('canvas').getContext('2d');metrics.font='600 15px "Segoe UI"';
 function paint(w,h){
  w=Math.max(300,w);h=Math.max(200,h);svg.setAttribute('viewBox',`0 0 ${w} ${h}`);svg.replaceChildren();const defs=S('defs'),marker=S('marker',{id:markerId,viewBox:'0 0 10 10',refX:8,refY:5,markerWidth:5,markerHeight:5,orient:'auto'});marker.append(S('path',{d:'M0 0L10 5L0 10Z',fill:'#344459'}));defs.append(marker);svg.append(defs);const art=S('g',{'data-anatomy-ink':'true'});art.innerHTML=d.illustration;svg.append(art);let box=art.getBBox();if(!box.width||!box.height)box={x:40,y:10,width:320,height:280};const scale=Math.min((w-264)/box.width,(h-32)/box.height),ox=w/2-(box.x+box.width/2)*scale,oy=h/2-(box.y+box.height/2)*scale;art.setAttribute('transform',`translate(${ox} ${oy}) scale(${scale})`);
  for(const side of ['l','r']){const bank=d.labels.filter(l=>(l.target[0]<600?'l':'r')===side).sort((a,b)=>a.target[1]-b.target[1]);for(const [i,l]of bank.entries()){
   const y=26+(h-52)*(i+.5)/Math.max(1,bank.length),tx=side==='l'?4:w-122,edge=side==='l'?124:w-126,px=ox+(l.target[0]-270)/1.65*scale,py=oy+(l.target[1]-65)/1.65*scale,lines=[''];
   for(const word of l.text.split(/\s+/)){const candidate=(lines.at(-1)+' '+word).trim();if(lines.at(-1)&&metrics.measureText(candidate).width>118)lines.push(word);else lines[lines.length-1]=candidate;}
   const line=S('path',{d:`M${edge} ${y}L${px} ${py}`,fill:'none',stroke:'#344459','stroke-width':1.5,'marker-end':`url(#${markerId})`});svg.append(line);lines.forEach((text,j)=>{const t=S('text',{x:tx,y:y-(lines.length-1)*11.5+j*23+5,'data-part':l.text},text);t.style.cssText='font:600 15px "Segoe UI",sans-serif;fill:#203448';svg.append(t)});
  }}
 }
 paint(width,Math.min(360,height-40));const ro=new ResizeObserver(()=>{if(svg.clientWidth>0&&svg.clientHeight>0)paint(svg.clientWidth,svg.clientHeight)});ro.observe(svg);return f;
}
window.ictlAnatomy={data,match,fromRef,forUnit,fromOps,figure,relevantToUnit};
})();
