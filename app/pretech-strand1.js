// Authored walkthrough renderer for Grade 7/8 Pre-technical Foundations only.
(function(){
let active=null;
const E=(tag,cls,text)=>{const n=document.createElement(tag);if(cls)n.className=cls;if(text!==undefined)n.textContent=text;return n};
const esc=value=>String(value??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const button=(text,fn,cls)=>{const b=E('button',cls,text);b.type='button';b.onclick=fn;return b};
function render(page,view,api){
active?.dispose();const plan=page.ptWalkthrough;
const state={index:0,safe:false,power:true,removed:false,equipped:false,action:'',blocked:false,ramCleared:false,removedKey:null,protectedKeys:new Set(),desktop:{on:true,saved:false,text:''}};
let workedStep=0;const seen=new Set();
const root=E('section','scene pt-lesson');root.setAttribute('aria-label',plan.title+' — interactive walkthrough');
root.innerHTML=`<header class="pt-heading"><small>Pre-technical Studies · Grade ${plan.grade}</small><h2>${esc(page.work?page.title:plan.title)}</h2></header><div class="pt-layout"><article class="pt-copy"><span class="pt-kicker"></span><h3></h3><div class="pt-explanation" dir="auto"></div><div class="pt-observation" role="status"></div></article><section class="pt-stage" aria-label="Interactive illustration"><div class="pt-art"></div><div class="pt-model-actions"></div></section></div><footer class="pt-controls"><button class="pt-reset" type="button">Start again</button><button class="pt-read" type="button">Read full notes</button><nav class="pt-steps" aria-label="Walkthrough steps"></nav><span class="pt-status"></span></footer>`;
view.append(root);document.body.classList.add('notes-focus');
const stage=root.querySelector('.pt-stage'),art=root.querySelector('.pt-art'),actions=root.querySelector('.pt-model-actions'),explanation=root.querySelector('.pt-explanation'),headline=root.querySelector('.pt-copy h3'),status=root.querySelector('.pt-status'),steps=root.querySelector('.pt-steps'),observation=root.querySelector('.pt-observation');
explanation.id='pt-lesson-explanation';explanation.setAttribute('aria-live','polite');
function actionButton(text,change,message){const b=button(text,()=>{const focus=document.activeElement===b,position=[...actions.children].indexOf(b);if(change()===false)return;draw();observation.textContent=typeof message==='function'?message():message;if(focus)actions.children[position]?.focus()});actions.append(b)}
function draw(){
 const current=plan.nodes[state.index];art.innerHTML=window.ictlPtArt.draw(plan,state,page,workedStep);
 for(const node of art.querySelectorAll('[data-node]')){
  node.classList.toggle('selected',node.dataset.node===current.key);node.setAttribute('aria-pressed',String(node.dataset.node===current.key));
  const choose=()=>{const key=node.dataset.node,focus=document.activeElement===node;select(plan.nodes.findIndex(n=>n.key===key));if(focus)art.querySelector('[data-node="'+key+'"]')?.focus()};node.onclick=choose;
  node.onkeydown=e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();choose()}};
 }
 actions.replaceChildren();if(plan.model==='extinguisher')actions.append(E('span','pt-training','Equipment use requires training and supervision.'));if(page.work)return;
 if(plan.model==='fire'&&state.index<3)actionButton(state.removed?'Restore all three sides':'Remove '+current.label,()=>{state.removed=!state.removed;state.removedKey=state.removed?current:null},()=>state.removed?current.label+' removed: the model fire stops.':'Heat, fuel and oxygen are present again.');
 if(['hazards','rules','habits'].includes(plan.model)&&current.key!=='online')actionButton(state.safe?'Inspect hazards again':'Compare a tidy arrangement',()=>{state.safe=!state.safe},()=>state.safe?'The clear route is visible. Faulty equipment still needs a trained person.':'Inspect the marked areas and explain each hazard.');
 if(plan.model==='ppe'||plan.model==='ppe-rules'&&['protection','dress'].includes(current.key))actionButton(state.equipped?'Hide the selected equipment':'Show the selected protection',()=>{state.equipped=!state.equipped},()=>state.equipped?'Locate where this item protects the body.':'Choose the correct protection for the task.');
 if(plan.model==='memory'){
  actionButton(state.power?'Switch model power off':'Switch model power on',()=>{state.power=!state.power;if(!state.power)state.ramCleared=true},()=>state.power?'Power is back. Lost working data does not reappear automatically.':'RAM contents are lost. ROM and saved storage retain their contents.');
  if(state.power&&state.ramCleared)actionButton('Load a working copy',()=>{state.ramCleared=false},'Data is loaded into RAM again. The saved copy remains on storage.');
 }
 if(plan.model==='extinguisher'&&['pull','aim','squeeze','sweep'].includes(current.key))actionButton('Demonstrate this part',()=>{state.action=current.key},current.label+': observe the selected part of the extinguisher.');
 if(plan.model==='online'||plan.model==='hazards'&&current.key==='online')actionButton(state.blocked?'Inspect again':current.key==='password'?'Lock the practice screen':'Reject the unsafe request',()=>{state.blocked=!state.blocked},()=>state.blocked?'Personal information has not been shared. Tell a trusted adult about worrying requests.':'Inspect the sender, request and link before responding.');
 if(plan.model==='security')actionButton(state.protectedKeys.has(current.key)?'Remove this protection layer':'Apply this protection layer',()=>{state.protectedKeys.has(current.key)?state.protectedKeys.delete(current.key):state.protectedKeys.add(current.key)},'Protection should address this risk. No one measure removes every threat.');
 if(['electrical','electrical-safe','help'].includes(plan.model))actionButton(state.safe?'Show the hazard again':'Show supply switched off',()=>{state.safe=!state.safe},()=>state.safe?'The model supply is off. In a real incident, keep clear until the scene is confirmed safe.':'Do not touch a person or equipment that may still be live.');
 if(plan.model==='desktop'){
  const input=E('textarea','pt-practice-input');input.placeholder='Type a short practice paragraph';input.setAttribute('aria-label','Practice document');input.value=state.desktop.text;input.disabled=!state.desktop.on;
  input.oninput=()=>{state.desktop.text=input.value;state.desktop.saved=false;art.innerHTML=window.ictlPtArt.draw(plan,state,page,workedStep)};actions.append(input);
  const save=button('Save practice copy',()=>{state.desktop.saved=true;draw();observation.textContent='Practice copy saved with the name My paragraph.'});save.disabled=!state.desktop.on;actions.append(save);
  actionButton(state.desktop.on?'Shut down the model':'Start the model',()=>{if(state.desktop.on&&state.desktop.text&&!state.desktop.saved){observation.textContent='Save your practice copy before shutting down.';return false}state.desktop.on=!state.desktop.on},()=>state.desktop.on?'Choose the program and begin the task.':'The model is off. Use the shutdown command when finishing work.');
 }
}
function showWorked(){
 root.querySelectorAll('.pt-notes-panel,.pt-device-panel').forEach(n=>n.remove()); interactive?.close();
 const work=page.work,direct=window.ictlAnswerDelivery?.mode(page)==='direct';root.querySelector('.pt-kicker').textContent=workedStep===0?'Read the question':direct||workedStep>work.steps.length?'Check the answer':'Work through the solution';
 if(workedStep===0){headline.textContent='Question';explanation.innerHTML=(page.steps?.[0]?.t||'').split('<p class="wk-go">')[0]}
 else if(!direct&&workedStep<=work.steps.length){const step=work.steps[workedStep-1];headline.textContent='Step '+workedStep;explanation.innerHTML=`<p>${step.line}</p>${step.why?`<p class="pt-why">${step.why}</p>`:''}`;
  const text=explanation.textContent.toLowerCase(),match=plan.nodes.findIndex(n=>text.includes(n.label.toLowerCase()));if(match>=0)state.index=match;
 }else{headline.textContent=work.alabel||'Answer';explanation.innerHTML=work.answer}
 explanation.classList.toggle('pt-compact', workedStep>work.steps.length&&explanation.textContent.length>320);
 const questionLabel=explanation.querySelector('.wk-q > i');if(questionLabel?.textContent.trim()==='Question')questionLabel.remove();
 window.ictlTypeset?.(explanation);status.textContent=direct?(workedStep?'Answer':'Question'):`${workedStep+1} / ${work.steps.length+2}`;draw();
}
function select(next){
 root.querySelectorAll('.pt-notes-panel,.pt-device-panel').forEach(n=>n.remove()); interactive?.close();
 state.index=Math.max(0,Math.min(plan.nodes.length-1,next));seen.add(state.index);observation.textContent='';
 if(page.work){draw();return}
 const current=plan.nodes[state.index];root.querySelector('.pt-kicker').textContent='Select · inspect · explain';headline.textContent=current.label;explanation.textContent=current.text;
 status.textContent=`${seen.size} / ${plan.nodes.length} explored`;
 steps.querySelectorAll('button').forEach((b,i)=>{b.classList.toggle('on',i===state.index);if(i===state.index)b.setAttribute('aria-current','step');else b.removeAttribute('aria-current')});draw();
}
if(!page.work)plan.nodes.forEach((node,i)=>{const b=button(String(i+1),()=>select(i));b.title=node.label;b.setAttribute('aria-label',node.label);steps.append(b)});
root.querySelector('.pt-reset').onclick=()=>{seen.clear();Object.assign(state,{index:0,safe:false,power:true,ramCleared:false,removed:false,equipped:false,blocked:false,action:''});state.protectedKeys.clear();workedStep=0;page.work?showWorked():select(0)};
root.querySelector('.pt-read').onclick=()=>{
 const panel=E('section','pt-notes-panel'),head=E('div','pt-notes-header');head.append(E('h3','',page.work?'Complete question and working':'Full lesson notes'),button('Back to diagram',()=>{panel.remove();root.querySelector('.pt-read').focus()}));
 const direct=window.ictlAnswerDelivery?.mode(page)==='direct',body=E('div','pt-notes-content');body.innerHTML=page.work?'<h4>Question</h4>'+(page.steps?.[0]?.t||'').split('<p class="wk-go">')[0]+(direct?'':'<ol>'+page.work.steps.map(s=>'<li>'+s.line+(s.why?'<p>'+s.why+'</p>':'')+'</li>').join('')+'</ol>')+'<h4>Answer</h4>'+page.work.answer+(direct?ictlAnswerDelivery.details(page):''):(page.steps||[]).map(s=>s.t).join('');
 panel.append(head,body);stage.append(panel);window.ictlTypeset?.(body);head.querySelector('button').focus();
};
const interactive=window.ictlJssInteractions?.install({root,page,picture:root,controls:root.querySelector('.pt-controls'),stop:()=>{},getBeat:()=>({caption:plan.nodes[state.index].text,visual:{kind:'none'}})});
const observer=new MutationObserver(()=>{if(!root.isConnected)dispose()});observer.observe(view,{childList:true});
function dispose(){observer.disconnect();interactive?.dispose();if(active?.root===root){active=null;document.body.classList.toggle('notes-focus',!!document.querySelector('.silent-notes,.pt-lesson,.model-lesson'))}}
active={root,dispose};page.work?showWorked():select(0);
return {
 advance(){if(page.work){if(workedStep<page.work.steps.length+1){workedStep=window.ictlAnswerDelivery?.mode(page)==='direct'?page.work.steps.length+1:workedStep+1;showWorked();return true}return false}if(state.index<plan.nodes.length-1){select(state.index+1);return true}return false},
 back(){if(page.work){if(workedStep>0){workedStep=window.ictlAnswerDelivery?.mode(page)==='direct'?0:workedStep-1;showWorked()}return true}if(state.index>0)select(state.index-1);return true}
};
}
const previous=kinds.npad;kinds.npad=(page,view,api)=>page.ptWalkthrough?.version===1?render(page,view,api):previous(page,view,api);
window.ictlPretechStrand1={render};
})();
