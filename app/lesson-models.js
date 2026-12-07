// Concrete lesson models. All state changes follow a learner action.
(function(){
const NS='http://www.w3.org/2000/svg',X=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const T=(x,y,s,cl='')=>`<text x="${x}" y="${y}" class="${cl}">${X(s)}</text>`;
const L=(x,y,a,b,cl='')=>`<path d="M${x} ${y}L${a} ${b}" class="${cl}"/>`;
const svg=body=>`<svg xmlns="${NS}" viewBox="0 0 640 400" role="group" aria-label="Lesson model"><defs><marker id="lm-arrow" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="m0 0 7 3.5L0 7Z" fill="#68a8bd"/></marker><pattern id="lm-dots" width="8" height="8" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.2" fill="#766384"/></pattern></defs>${body}</svg>`;
const hit=(key,label,body)=>`<g data-lm-part="${key}" role="button" tabindex="0" aria-label="${X(label)}" class="lm-part">${body}</g>`;
const label=(key,x,y,s,body)=>hit(key,s,body+T(x,y,s));
const info={
 roof:{roof:'The roof is the catchment surface. Keep it clean.',gutter:'A sloping gutter carries runoff towards the downpipe.',flush:'A first-flush device diverts the first dirty runoff. It does not make the remaining water safe to drink.',tank:'A covered tank stores water. Use a firm base, a tap and an overflow.',pan:'A water pan needs a silt trap, controlled overflow and fencing.'},
 dryer:{frame:'A stable frame supports the dryer.',base:'The dark base absorbs energy from sunlight.',tray:'Mesh trays support thin layers of vegetables while allowing air to circulate.',cover:'A transparent cover admits sunlight and helps protect the food.',vent:'Screened low and high vents allow air to move while excluding insects.'},
 player:{head:'Begin with an oval for the head and a light proportion guide.',spine:'Use an action line for the spine and position the shoulders and hips.',arms:'Serving uses a raised striking arm; volleying uses both hands above the forehead.',legs:'Place the legs apart in a balanced action pose.',dots:'Pointillism uses closer dots for darker areas and wider spacing for lighter areas.'},
 handaxe:{point:'Show the pointed end in the outline.',edge:'Show flaked cutting edges on the sides.',grip:'The broad base is the area held in the hand; this example has no attached wooden handle.'},
 instruments:{pencil:'Use a harder pencil for light construction lines and a softer pencil for final lines.',ruler:'Use the ruler to measure lengths and draw straight lines.',square:'A 45° set square helps draw receding lines at 45°.',protractor:'A protractor measures and marks angles.',compass:'Use the compass to draw circles and arcs.',eraser:'Rub out unwanted construction lines carefully.'}
};
function roof(c,s){
 if(s.variant==='pan')return pan(c,s);
 let b='<rect x="45" y="181" width="214" height="173" rx="4" fill="#e9dfd1"/><path d="M25 182 151 68 279 182Z" fill="#bba1c8" stroke="#8f739e" stroke-width="3"/><rect x="118" y="262" width="65" height="92" fill="#bda78d"/>';
 b=label('roof',148,42,'Roof catchment',b);
 b+=label('gutter',308,116,'Sloping gutter','<path d="M52 183 281 198 316 198" fill="none" stroke="#8aa9b1" stroke-width="12"/>');
 b+=label('flush',307,295,'First flush','<path d="M316 195v80m0-58h77v16" fill="none" stroke="#91b8c4" stroke-width="12"/><rect x="297" y="263" width="38" height="79" rx="6" fill="#d7d9dc"/>');
 b+=label('tank',491,80,'Covered storage tank','<rect x="400" y="141" width="184" height="199" rx="33" fill="#dce7ed" stroke="#9ab4bd" stroke-width="3"/><ellipse cx="492" cy="143" rx="92" ry="19" fill="#c9d8de"/><path d="M402 147h180" stroke="#9ab4bd" stroke-width="3"/><path d="M584 198h25v47m-26 65h24v18" stroke="#8dabb4" stroke-width="10" fill="none"/><rect x="389" y="340" width="207" height="23" fill="#b6ae9e"/>');
 if(s.rain){b+='<g class="lm-rain">'+Array.from({length:12},(_,i)=>L(45+i*17,64,39+i*17,84,'lm-water')).join('')+'</g>';
 b+=s.flush?'<path d="M54 182 281 197h35v104" class="lm-flow"/>':'<path d="M54 182 281 197h35v20h77v26h12" class="lm-flow"/><path d="M416 279h152v45H416Z" fill="#a4d8e6"/>';
 }
 return svg(b+T(320,390,s.rain?(s.flush?'First runoff is diverted.':'Runoff follows the gutter into storage.'):'Switch on rain to trace the water path.','lm-note'));
}
function pan(c,s){return svg('<path d="M25 115h160l96 152h219l115-152v255H25Z" fill="#d8c69c" stroke="#af9972" stroke-width="3"/><path d="M202 190h335l-37 77H281Z" fill="#acd9e6"/><rect x="104" y="149" width="75" height="45" rx="5" fill="#b7b2a1"/><path d="M25 165h92m62 0 83 48m272 0h80" class="lm-flow"/>'+T(136,134,'Silt trap')+T(369,311,'Compacted sides and base')+T(564,186,'Overflow')+'<path d="M52 70v100m62-100v60m465-60v60m42-60v100M52 91h569M52 116h569" class="lm-fence"/>'+T(325,57,'Fence and control access')+T(320,373,'A schematic cross-section, not a construction specification.','lm-note'))}
function dryer(c,s){let b='<circle cx="80" cy="64" r="28" fill="#e7bf61"/><path d="M108 85 214 156m-89-93 110 75" stroke="#e7bf61" stroke-width="5" marker-end="url(#lm-arrow)"/><path d="M141 210 420 126 547 212 269 299Z" fill="#e7cfad" stroke="#a48869" stroke-width="4"/><path d="M141 210v94l128 51V299m278-87v93l-278 50" fill="#e5d5bc" stroke="#a48869" stroke-width="4"/>'+label('frame',159,372,'Frame and legs','<path d="M155 308v59m116-13v35m257-82v59" stroke="#9c8061" stroke-width="9"/>');
 if(s.phase>=1)b+=label('base',351,343,'Dark base','<path d="M158 221 418 143 526 215 267 284Z" fill="#69626b"/>');
 if(s.phase>=2)b+=label('tray',509,99,'Mesh tray','<path d="M166 201 415 126 517 193 267 268Z" fill="#c6c7ba" stroke="#898f82" stroke-width="3"/>'+Array.from({length:6},(_,i)=>`<ellipse cx="${235+i*38}" cy="${199-i*5}" rx="18" ry="9" fill="#8cac7b"/>`).join(''));
 if(s.phase>=3)b+=label('cover',356,47,'Transparent cover','<path d="M140 164 420 78 552 166 268 253Z" fill="#d8eff166" stroke="#9fc5d1" stroke-width="4"/>');
 if(s.phase>=4)b+=label('vent',85,276,'Screened vents','<rect x="167" y="258" width="39" height="27" fill="#b5a68f" stroke="#8d806e"/>'+L(170,260,201,282)+L(171,283,201,260)+'<rect x="475" y="223" width="39" height="27" fill="#b5a68f" stroke="#8d806e"/>');
 if(s.air&&s.phase>=4)b+='<path d="M92 287 185 270 284 207 427 148 542 81" class="lm-flow"/>'+T(555,60,'Warm, moist air out','lm-small');
 return svg(b+T(320,395,'Explore the parts; the model does not predict drying time.','lm-note'));}
function player(c,s){const scale=35,y=74;let b='';
 if(s.guide){for(let i=0;i<=8;i++)b+=L(180,y+i*scale,425,y+i*scale,'lm-guide')+T(155,y+i*scale+5,i===0?'0':String(i),'lm-small');b+=T(485,239,c.headCm?`8 × ${c.headCm} cm`:'8 head units','lm-small');if(c.headCm)b+=T(485,270,(8*c.headCm)+' cm','lm-small')}
 const head='<ellipse cx="305" cy="91.5" rx="15" ry="17.5" fill="#c59b7d" stroke="#886f67" stroke-width="2"/>';
 const arms=s.pose==='volley'?'M276 139 257 105 283 60M333 139 352 105 328 60':'M277 139 254 102 266 27M333 139 383 159 407 133';
 b+=hit('head','Head',head);
 if(s.phase>=1)b+=hit('spine','Spine and proportions','<path d="M305 110v104m-32-74h65m-54 71h44" stroke="#aa91b9" stroke-width="3" fill="none"/>');
 if(s.phase>=2)b+=hit('arms','Arm position',`<path class="lm-limbs" d="${arms}"/>`)+hit('legs','Leg position','<path class="lm-limbs" d="M286 211 263 281 231 354M325 211 345 282 380 354"/>')+`<circle cx="${s.pose==='volley'?305:418}" cy="${s.pose==='volley'?33:120}" r="18" fill="#edcf86" stroke="#bfa75f" stroke-width="2"/>`;
 if(s.phase>=3)b+='<path d="m277 139 28-19 29 19-5 74h-50Z" fill="#b39bce" stroke="#806994" stroke-width="2"/><path d="M279 210h50l8 41h-30l-4-25-4 25h-30Z" fill="#8e9bb4"/>';
 if(s.phase>=4)b+=hit('dots','Pointillism shading','<path d="m277 139 13 11 2 58h-13Z" fill="url(#lm-dots)"/>');
 return svg(b+T(320,383,s.pose==='volley'?'Volley: hands above the forehead.':'Serve: striking arm raised; other hand supports the ball.','lm-note'));}
function scale(c,s){const rf=c.rf||50,max=c.max||4,unit=c.unit||'m',real=c.real||2.3,dx=520/(max+1),x0=65+dx,y=228,w=dx*max;let b=T(320,38,'Plain scale · RF 1 : '+rf,'lm-title');
 b+=L(x0,y,x0+w,y,'lm-outline');if(s.phase>=1){for(let i=0;i<=max;i++)b+=L(x0+i*dx,y-15,x0+i*dx,y+15,'lm-outline')+T(x0+i*dx,y+48,i+' '+(i===max?unit:''));}
 if(s.phase>=2){b+=L(x0-dx,y,x0,y,'lm-outline');for(let i=1;i<=10;i++)b+=L(x0-i*dx/10,y-10,x0-i*dx/10,y+10,'lm-outline')+(i%2===0?T(x0-i*dx/10,y+43,String(i),'lm-small'):'');b+=T(x0-dx/2,y+82,unit==='m'?'decimetres':'tenths','lm-small');}
 if(s.phase>=3){const chosen=Number(s.measure??real),whole=Math.floor(chosen+1e-8),tenth=Math.round((chosen-whole)*10),a=x0-tenth*dx/10,bx=x0+whole*dx;b+=`<path d="M${a} 205 ${a} 150H${bx}V205" fill="none" stroke="#bd8e42" stroke-width="3"/><circle cx="${(a+bx)/2}" cy="150" r="5" fill="#bd8e42"/>`+T((a+bx)/2,127,chosen.toFixed(1)+' '+unit,'lm-measure');}
 b+=T(320,351,`${max} ${unit} = ${max*(unit==='m'?100:1)} cm; drawing length = ${Number((max*(unit==='m'?100:1)/rf).toFixed(3))} cm`,'lm-note');return svg(b+T(320,387,'The left subdivision is additional to the main scale.','lm-note'));}
function axe(c,s){let b='';if(s.phase>=0)b+='<path d="M320 51q-55 50-87 116t-25 103q22 58 112 64 89-8 112-64-6-67-26-103T320 51Z" fill="#d5d0c3" stroke="#8e887f" stroke-width="3"/>';
 if(s.phase>=1)b+='<path d="m320 51-12 84-75 32 47 39-72 64 86-12 26 76 30-91 82 27-77-66 51-37-70-31Z" fill="#bfb8ad" stroke="#8e887f" stroke-width="2"/>';
 if(s.phase>=2)b+=label('point',470,54,'Point',L(323,57,443,46))+label('edge',495,183,'Flaked edge',L(407,172,461,176))+label('grip',126,310,'Broad grip area',L(247,300,180,306));
 return svg(b+T(320,382,'Schematic handaxe: outline, flake scars and labels.','lm-note'));}
function oblique(c,s){
 const dims=s.dimensions||c.dimensions,shape=s.shape||c.shape||'box',ratio=dims?165/dims.w:1,w=dims?dims.w*ratio:165,h=dims?dims.h*ratio:139,x=180,y=305-h;
 const front=shape==='L'?[[x,y+h],[x+w,y+h],[x+w,y+h-h*.4],[x+w*.42,y+h-h*.4],[x+w*.42,y],[x,y]]:[[x,y+h],[x+w,y+h],[x+w,y],[x,y]];
 const trueDepth=dims?dims.d*ratio:100,drawn=s.proj==='cavalier'?trueDepth:trueDepth/2,off=[drawn*Math.cos(s.angle*Math.PI/180),-drawn*Math.sin(s.angle*Math.PI/180)],back=front.map(([a,b])=>[a+off[0],b+off[1]]),poly=ps=>ps.map(p=>p.join(',')).join(' ');
 let b=T(320,35,s.proj==='cavalier'?'Cavalier: full depth':'Cabinet: half depth','lm-title');
 if(s.phase>=3&&typeof OB!=='undefined')b+='<g class="oblsvg">'+OB.block(OB.prism(front,{x:off[0],y:off[1]}),{hidden:true})+'</g>';
 else{b+=`<polygon points="${poly(front)}" fill="#ecdfc3" stroke="#997b54" stroke-width="3"/>`;if(s.phase>=1)front.forEach((p,i)=>b+=L(...p,...back[i],'lm-guide'));if(s.phase>=2)b+=`<polygon points="${poly(back)}" fill="none" stroke="#987ba9" stroke-width="2" stroke-dasharray="5 5"/>`;}
 if(dims){b+=T(260,338,'Front: '+dims.w+' × '+dims.h+' '+dims.unit,'lm-small');if(s.phase>=1)b+=T(472,162,'Drawn depth: '+(dims.d/(s.proj==='cavalier'?1:2))+' '+dims.unit,'lm-small');}
 b+=T(505,101,s.angle+'°','lm-small');return svg(b+T(320,374,dims?'Use the measurements stated in the question.':'Construction model; the front face keeps its true shape.','lm-note'));
}
function instruments(c,s){const items=[['pencil','Pencil','<path d="m72 72 55 47-9 13-55-47-9-19Z" fill="#d5b56f"/>'],['ruler','Ruler','<rect x="228" y="70" width="173" height="37" rx="4" fill="#d7c9a2"/>'+Array.from({length:15},(_,i)=>L(238+i*10,71,238+i*10,85+(i%5===0?10:0))).join('')],['square','45° set square','<path d="M459 127V46l81 81Zm16-16h30l-30-30Z" fill="#c2d9db" fill-rule="evenodd"/>'],['protractor','Protractor','<path d="M36 276a70 70 0 0 1 140 0Z" fill="#d6e3e6" stroke="#a4bbc4"/>'+Array.from({length:7},(_,i)=>{const a=i*Math.PI/6;return L(106+Math.cos(a)*60,276-Math.sin(a)*60,106+Math.cos(a)*70,276-Math.sin(a)*70)}).join('')],['compass','Compass','<path d="M309 205 278 281m31-76 39 76" stroke="#9b89ac" stroke-width="9" fill="none"/><circle cx="309" cy="205" r="12" fill="#c6b4d5"/>'],['eraser','Eraser','<path d="m459 226 61-18 24 39-61 18Z" fill="#dcc1c5" stroke="#b59aa4"/>']];return svg(items.map(([key,name,shape],i)=>hit(key,name,shape+T(106+(i%3)*207, i<3?166:329,name))).join(''))}
function uses(c,s){let b=T(320,37,s.object==='shelf'?'Bookshelf':s.object==='carton'?'Packing carton':'Wardrobe','lm-title');b+='<path d="M194 125 264 55h202v221l-70 70H194Z" fill="#cdb9a0" stroke="#a28c72" stroke-width="3"/><path d="M194 125h202v221H194Z" fill="#e8d8c1" stroke="#a28c72" stroke-width="3"/><path d="M194 125 264 55h202l-70 70m0 0 70-70m-70 70v221" class="lm-outline"/>';
 if(s.object==='shelf')b+=[178,230,282].map(y=>'<rect x="204" y="'+y+'" width="183" height="10" fill="#b7a087"/>').join('')+Array.from({length:7},(_,i)=>`<rect x="${211+i*23}" y="${i%2?196:248}" width="17" height="32" fill="${i%2?'#9cb7a1':'#b09dbf'}"/>`).join('');else if(s.object==='carton')b+='<path d="M295 126v220M295 126l70-70" stroke="#c1a267" stroke-width="12" fill="none"/>';else b+='<path d="M295 126v220" class="lm-outline"/><circle cx="282" cy="234" r="5" fill="#a38b61"/><circle cx="309" cy="234" r="5" fill="#a38b61"/>';
 return svg(b+T(320,384,'The front face shows detail; the sloping edges show depth.','lm-note'));}
const types={roof,pan,dryer,player,scale,handaxe:axe,oblique,instruments,uses};
const defaults={roof:{rain:false,flush:true},pan:{},dryer:{phase:0,air:false},player:{phase:0,pose:'serve',guide:true},scale:{phase:0,measure:2.3},handaxe:{phase:0},oblique:{phase:0,angle:45,proj:'cabinet'},instruments:{},uses:{object:'wardrobe'}};
function mount(host,plan){
 const type=plan.type,state={...(defaults[type]||{}),...(plan.initial||{})},art=document.createElement('div'),controls=document.createElement('div'),detail=document.createElement('p');
 art.className='lm-art';controls.className='lm-controls';detail.className='lm-detail';detail.setAttribute('role','status');host.classList.add('lm-host');host.append(art,controls,detail);
 const descriptions=info[type]||{},c=plan.data||{};
 const button=(label,fn)=>{const b=document.createElement('button');b.type='button';b.textContent=label;b.onclick=()=>{fn();draw()};controls.append(b);return b};
 const stages={dryer:['Frame','Dark base','Mesh tray','Cover','Screened vents'],player:['Head and guide','Spine','Action lines','Body shapes','Pointillism'],scale:['Main line','Main divisions','Left subdivisions','Read a length'],handaxe:['Outline','Flaked edges','Labels'],oblique:['Front face','Depth lines','Back edges','Visible edges']};
 function draw(){
  const focus=document.activeElement?.dataset?.lmPart;art.innerHTML=(types[type]||instruments)(c,state);controls.replaceChildren();
  for(const n of art.querySelectorAll('[data-lm-part]')){const choose=()=>{art.querySelectorAll('.lm-selected').forEach(x=>x.classList.remove('lm-selected'));n.classList.add('lm-selected');detail.textContent=descriptions[n.dataset.lmPart]||n.getAttribute('aria-label');};n.onclick=choose;n.onkeydown=e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();choose()}};if(n.dataset.lmPart===focus)n.focus()}
  if(stages[type]){const group=document.createElement('div');group.className='lm-build-stages';controls.append(group);stages[type].forEach((label,i)=>{const b=document.createElement('button');b.type='button';b.textContent=label;b.setAttribute('aria-pressed',String(state.phase===i));b.onclick=()=>{state.phase=i;draw();[...controls.querySelectorAll('.lm-build-stages button')][i]?.focus()};group.append(b)})}
  if(type==='roof'){button(state.variant==='pan'?'Show roof catchment':'Show a water pan',()=>{state.variant=state.variant==='pan'?'roof':'pan'});if(state.variant!=='pan'){button(state.rain?'Stop rain':'Trace rainwater',()=>{state.rain=!state.rain;detail.textContent=state.rain?'Trace where the runoff goes.':'Rain is stopped.'});button(state.flush?'Route to tank':'Divert first flush',()=>{state.flush=!state.flush;detail.textContent=state.flush?'The first runoff is diverted away from storage.':'Later runoff follows the pipe to storage; it still needs appropriate treatment before drinking.'});}}
  if(type==='dryer')button(state.air?'Hide air path':'Trace airflow',()=>{state.air=!state.air;state.phase=4;detail.textContent='Air enters below, warms and exits through the screened upper vent.'});
  if(type==='player'){button(state.pose==='serve'?'Compare volleying pose':'Compare serving pose',()=>{state.pose=state.pose==='serve'?'volley':'serve';state.phase=Math.max(2,state.phase)});button(state.guide?'Hide proportion guide':'Show proportion guide',()=>state.guide=!state.guide)}
  if(type==='scale'){const label=document.createElement('label');label.textContent='Read a length: ';const range=document.createElement('input');range.type='range';range.min=.1;range.max=c.max||4;range.step=.1;range.value=state.measure;range.setAttribute('aria-label','Length on plain scale');range.oninput=()=>{state.measure=Number(range.value);state.phase=3;art.innerHTML=scale(c,state);detail.textContent=state.measure.toFixed(1)+' '+(c.unit||'m')};label.append(range);controls.append(label)}
  if(type==='oblique'){button(state.proj==='cabinet'?'Compare cavalier':'Compare cabinet',()=>{state.proj=state.proj==='cabinet'?'cavalier':'cabinet';state.phase=3});}
  if(type==='uses')for(const [value,name]of [['wardrobe','Wardrobe'],['carton','Packing carton'],['shelf','Bookshelf']]){const b=button(name,()=>state.object=value);b.setAttribute('aria-pressed',String(state.object===value))}
  if(!plan.zoomed)button('Enlarge model',()=>{
   const dialog=document.createElement('dialog'),header=document.createElement('header'),title=document.createElement('h3'),close=document.createElement('button'),large=document.createElement('div');dialog.className='lm-expanded';title.textContent=plan.title||'Explore the model';close.type='button';close.textContent='Back to lesson';header.append(title,close);dialog.append(header,large);host.append(dialog);const expanded=mount(large,{...plan,zoomed:true,initial:{...state}});close.onclick=()=>dialog.close();dialog.addEventListener('close',()=>{Object.assign(state,expanded.state);expanded.dispose();dialog.remove();draw();[...controls.querySelectorAll('button')].find(b=>b.textContent==='Enlarge model')?.focus()},{once:true});dialog.showModal();close.focus();
  });
 }
 draw();
 return {state,setPhase(phase){if(stages[type])state.phase=Math.min(stages[type].length-1,Math.max(0,phase));draw()},set(patch){Object.assign(state,patch);draw()},reset(){Object.assign(state,defaults[type],plan.initial||{});detail.textContent='';draw()},dispose(){host.replaceChildren()}};
}
window.ictlLessonModels={mount,types:Object.keys(types),svg:(plan,state={})=>(types[plan.type]||instruments)(plan.data||{},{...(defaults[plan.type]||{}),phase:4,...state})};
})();
