// Shared delivery for authored, manipulable lesson models in notes and Watch & Learn.
(function(){
const E=(tag,cls,text)=>{const n=document.createElement(tag);if(cls)n.className=cls;if(text!==undefined)n.textContent=text;return n};
const plain=html=>{const n=E('div');n.innerHTML=html||'';return n.textContent.trim()};
const btn=(text,fn,cls)=>{const b=E('button',cls,text);b.type='button';b.onclick=fn;return b};
function units(page){
 if(page.work&&window.ictlAnswerDelivery?.mode(page)==='direct')return [{title:'Question',sourceIndex:0,html:(page.steps?.[0]?.t||'').split('<p class="wk-go">')[0]},{title:'Answer',sourceIndex:page.work.steps.length+1,html:ictlAnswerDelivery.answer(page)}];
 if(page.work)return [{title:'Question',html:(page.steps?.[0]?.t||'').split('<p class="wk-go">')[0]},...page.work.steps.map((s,i)=>({title:'Step '+(i+1),html:'<p>'+s.line+'</p>'+(s.why?'<p>'+s.why+'</p>':'')})),{title:page.work.alabel||'Answer',html:page.work.answer}];
 if(page.type==='board'){const shown=window.ictlAnswerDelivery?.board(page,ictlJssNotes.context(page))||page;return shown.beats.map((b,i)=>({title:b.answerRole?({question:'Question',answer:'Answer',illustration:'Diagram'}[b.answerRole]):page.learningModel.labels?.[i]||'Explore '+(i+1),sourceIndex:b.answerSourceIndex??i,html:'',text:b.full||b.say||'',board:b}));}
 return (page.steps||[]).map((s,i)=>{const node=E('div');node.innerHTML=s.t||'';const h=node.querySelector('h3,h4'),title=h?.textContent||page.learningModel.labels?.[i]||'Explore '+(i+1);h?.remove();return {title,html:node.innerHTML}});
}
function render(page,view,api){
 const plan=page.learningModel,parts=units(page);let index=0,disposed=false;
 const root=E('section','scene model-lesson');root.setAttribute('aria-label',page.title+' — explore and practise');
 const heading=E('header','ml-heading');heading.append(E('small','',(window.ictl?.ctx?.subject?.title||'Lesson')),E('h2','',page.title));
 const layout=E('div','ml-layout'),copy=E('article','ml-copy'),step=E('span','ml-kicker'),title=E('h3'),text=E('div','ml-text'),stage=E('section','ml-model');text.dir='auto';text.setAttribute('aria-live','polite');stage.setAttribute('aria-label','Explore the lesson model');copy.append(step,title,text);layout.append(copy,stage);
 const controls=E('footer','ml-controls'),reset=btn('Start again',()=>{model.reset();show(0)},'ml-reset'),read=btn('Full notes',()=>readNotes()),sections=E('select','ml-sections'),status=E('span','ml-status');sections.setAttribute('aria-label','Lesson section');parts.forEach((p,i)=>{const option=E('option','',(i+1)+'. '+p.title);option.value=i;sections.append(option)});sections.onchange=()=>show(Number(sections.value));controls.append(reset,read,sections,status);
 root.append(heading,layout,controls);view.append(root);document.body.classList.add('notes-focus');
 const model=ictlLessonModels.mount(stage,plan);
 const interaction=window.ictlJssInteractions?.install({root,page,picture:root,controls,stop:()=>{},getBeat:()=>({caption:plain(parts[index].html||parts[index].text),visual:{kind:'model'}})});
 function show(next){
  root.querySelectorAll('.ml-notes').forEach(n=>n.remove());interaction?.close();index=Math.max(0,Math.min(parts.length-1,next));const p=parts[index];step.textContent=page.work?(index===0?'Read and inspect':index===parts.length-1?'Check your answer':'Work through the solution'):'Select · observe · explain';title.textContent=p.title;
  if(p.html)text.innerHTML=p.html;else text.textContent=p.text;const q=text.querySelector('.wk-q>i');if(q?.textContent==='Question')q.remove();
  copy.scrollTop=0;sections.value=index;status.textContent=(index+1)+' / '+parts.length;
  const state=plan.states?.[p.sourceIndex??index];if(state)model.set(state);else if(plan.type!=='roof'&&plan.type!=='pan'&&plan.type!=='instruments')model.setPhase(Math.min(p.sourceIndex??index,4));
  window.ictlTypeset?.(text);
 }
 function readNotes(){
  const panel=E('section','ml-notes'),head=E('header');head.append(E('h3','','Complete lesson notes'),btn('Back to model',()=>{panel.remove();read.focus()}));const body=E('div','ml-notes-body');
  parts.forEach(p=>{const section=E('section');section.append(E('h4','',p.title));const t=E('div');if(p.html)t.innerHTML=p.html;else t.textContent=p.text;section.append(t);body.append(section)});panel.append(head,body);root.append(panel);window.ictlTypeset?.(body);head.querySelector('button').focus();panel.onkeydown=e=>{if(e.key==='Escape'){panel.remove();read.focus()}};
 }
 const observer=new MutationObserver(()=>{if(!root.isConnected)dispose()});observer.observe(view,{childList:true});
 function dispose(){if(disposed)return;disposed=true;observer.disconnect();interaction?.dispose();document.body.classList.toggle('notes-focus',!!document.querySelector('.silent-notes,.pt-lesson,.model-lesson'))}
 show(0);
 return {advance(){if(index<parts.length-1){show(index+1);return true}return false},back(){if(index>0)show(index-1);return true},destroy:dispose};
}
for(const kind of ['npad','board']){const base=kinds[kind];kinds[kind]=(p,v,a)=>p.learningModel&&window.ictlLessonModels?.types.includes(p.learningModel.type)?render(p,v,a):base(p,v,a)}
// Revision sheets use the same model geometry in its completed state.
const baseRevision=kinds.revnotes;kinds.revnotes=(p,v,a)=>{
 const result=baseRevision(p,v,a);const sheet=v.querySelector('.revsheet');if(sheet)for(const plan of p.learningModels||[]){const figure=E('figure','rv-fig ml-revision-model'),art=E('div','lm-art');art.innerHTML=ictlLessonModels.svg(plan);figure.append(E('figcaption','',plan.title||'Lesson diagram'),art);const section=sheet.querySelector('.rv-sec');section?section.prepend(figure):sheet.append(figure)}return result;
};
window.ictlModelWalkthrough={render,units};
})();
