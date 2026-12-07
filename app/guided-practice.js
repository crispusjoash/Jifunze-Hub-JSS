// Source-based practice with an editable draft and explicit self-review.
(function(){
const drafts=new WeakMap(),E=(tag,cls,text)=>{const n=document.createElement(tag);if(cls)n.className=cls;if(text!==undefined)n.textContent=text;return n},B=(text,fn,cls)=>{const b=E('button',cls,text);b.type='button';b.onclick=fn;return b};
function render(page,view,api){
 const checks=[],plan=page.guidedPractice,ctx=ictlJssNotes.context(page),sw=ctx.folder==='kiswahili',saved=drafts.get(page)||{text:'',checked:new Set()};drafts.set(page,saved);let selection=0,disposed=false,model=null;
 const root=E('section','scene silent-notes guided-practice');root.dataset.state='paused';root.setAttribute('aria-label',page.title);
 const header=E('header','gp-heading');header.append(E('small','',ictl.ctx.subject?.title||'Practice'),E('h2','',sw?'Jizoeze':'Use what you have learned'));
 const layout=E('div','gp-layout'),left=E('section','gp-task'),goal=E('h3','',plan.goal),instruction=E('p','gp-instruction',sw?'Kagua hoja hizi, kisha andika jibu lako.':plan.mode==='actions'?'Use the checklist as you work on the task.':'Review the points, then explain the idea in your own words.'),list=E('ol','gp-points');left.append(goal,instruction,list);
 const right=E('section','gp-work'),tabs=E('nav','gp-tabs'),panel=E('div','gp-panel'),status=E('p','gp-feedback');status.setAttribute('role','status');right.append(tabs,panel,status);layout.append(left,right);
 const footer=E('footer','sn-controls gp-controls'),reset=B(sw?'Anza tena':'Start again',()=>{saved.text='';saved.checked.clear();checks.forEach(x=>x.checked=false);show('draft');progress()}),review=E('span','sn-status');footer.append(reset,review);root.append(header,layout,footer);view.append(root);document.body.classList.add('notes-focus');
 for(const [i,s]of page.work.steps.entries()){const li=E('li'),label=E('label'),check=E('input'),text=E('div','gp-point');checks.push(check);check.type='checkbox';check.checked=saved.checked.has(i);check.onchange=()=>{check.checked?saved.checked.add(i):saved.checked.delete(i);progress()};text.innerHTML=s.line+(s.why?'<p>'+s.why+'</p>':'');label.append(check,text);li.append(label);list.append(li)}
 const primary=(ctx.topic?.items||[]).flatMap(i=>i.pages||[]).filter(p=>p.type==='npad'&&!p.work),reference=primary.map(p=>p.steps?.map(s=>s.t).join('\n')||'').join('\n');
 const images=[];for(const p of primary)for(const u of ictlTopicWorkspace.sections(p)){const presentation=ictlTopicWorkspace.presentation(u,p);if(presentation.kind==='gallery')for(const image of presentation.images)if(!images.some(x=>x.img===image.img))images.push(image)}
 const choices=[['draft',sw?'Jibu lako':'Your response'],['notes',sw?'Maelezo':'Review lesson notes'],...(images.length?[['picture',sw?'Kielelezo':'Inspect illustration']]:[])];
 for(const [key,label]of choices){const b=B(label,()=>show(key));b.dataset.tab=key;tabs.append(b)}
 function show(key){
  model?.dispose?.();model=null;panel._imageResize?.disconnect();panel.replaceChildren();selection=key;tabs.querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.tab===key)));
  if(key==='draft'){
   const input=E('textarea','gp-draft');input.dir='auto';input.placeholder=sw?'Andika jibu au mfano wako hapa.':'Write your response or example here.';input.setAttribute('aria-label',sw?'Jibu lako':'Your practice response');input.value=saved.text;input.oninput=()=>saved.text=input.value;panel.append(input,B(sw?'Linganisha na hoja':'Compare with the reference points',()=>{status.textContent=sw?'Linganisha jibu lako na hoja za somo.':'Compare your draft with the points on the left. Add any explanation or example you missed.';list.classList.add('gp-reviewing')}));
  }else if(key==='notes'){const n=E('div','gp-source');n.innerHTML=reference||page.work.answer;panel.append(n);window.ictlTypeset?.(n)}
  else{panel.classList.add('sn-picture');ictlSilentRenderer.paint(panel,{kind:'gallery',items:images.slice(0,1)},null,page);if(images.length>1){const select=E('select','gp-image-select');select.setAttribute('aria-label','Lesson illustration');images.forEach((im,i)=>{const o=E('option','',im.label||ictlJssVisuals.assets[im.img]?.label||'Illustration '+(i+1));o.value=i;select.append(o)});select.onchange=()=>{ictlSilentRenderer.paint(panel,{kind:'gallery',items:[images[Number(select.value)]]},null,page);panel.append(select)};panel.append(select)}}
  if(key!=='picture')panel.classList.remove('sn-picture');
 }
 function progress(){review.textContent=sw?saved.checked.size+' / '+page.work.steps.length+' zimekaguliwa':saved.checked.size+' / '+page.work.steps.length+' reviewed';if(saved.checked.size===page.work.steps.length)status.textContent=sw?'Sasa linganisha jibu lako na maelezo.':'All points reviewed. Compare your response with the lesson notes.'}
 const interaction=ictlJssInteractions?.install({root,page,picture:root,controls:footer,stop:()=>{},getBeat:()=>({caption:plan.goal,visual:{kind:'none'}})});
 const observer=new MutationObserver(()=>{if(!root.isConnected)dispose()});observer.observe(view,{childList:true});function dispose(){if(disposed)return;disposed=true;observer.disconnect();panel._imageResize?.disconnect();interaction?.dispose();document.body.classList.toggle('notes-focus',!!document.querySelector('.silent-notes,.pt-lesson,.model-lesson'))}
 show('draft');progress();window.ictlTypeset?.(list);
 return {advance(){return false},back(){return false},destroy:dispose};
}
const base=kinds.npad;kinds.npad=(p,v,a)=>p.guidedPractice&&!p.ptWalkthrough&&!p.learningModel?render(p,v,a):base(p,v,a);
window.ictlGuidedPractice={render};
})();
