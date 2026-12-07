// Source-based topic explorers: complete sections, relevant figures and learner choices.
(function(){
const E=(tag,cls,text)=>{const n=document.createElement(tag);if(cls)n.className=cls;if(text!==undefined){n.textContent=text;window.ictlTypeset?.(n)}return n};
const clean=html=>{const n=E('div');n.innerHTML=html||'';return n.textContent.replace(/\s+/g,' ').trim()};
const B=(text,fn,cls)=>{const n=E('button',cls,text);n.type='button';n.onclick=fn;return n};
function sections(page){
 const beats=ictlJssNotes.make(page).beats,groups=[];let cursor=0;
 for(const [stepIndex,step]of(page.steps||[]).entries()){
  const node=E('div');node.innerHTML=step.t||'';const heading=node.querySelector('h3,h4'),number=node.textContent.match(/\bStep\s+(\d+)\b/i),fallback=number?'Step '+number[1]:(page.steps.length>1?'Section '+(stepIndex+1):page.title),title=(heading?.textContent||step.h||fallback||'Section').replace(/\s*\(continued\)\s*/i,'').trim();heading?.remove();
  const chunks=ictlJssNotes.chunks(step.t),visuals=beats.slice(cursor,cursor+chunks.length).map(b=>b.visual);cursor+=chunks.length;
  const previous=groups.at(-1);if(heading&&previous?.title===title&&!number){previous.html+='\n'+node.innerHTML;previous.visuals.push(...visuals);for(const data of step.teaching||[]){const signature=d=>JSON.stringify(d,(k,v)=>k==='source'?undefined:v);if(!previous.teaching.some(d=>signature(d)===signature(data)))previous.teaching.push(data)}}else groups.push({title,html:node.innerHTML,visuals,teaching:[...(step.teaching||[])]});
 }
 return groups;
}
function facts(html){
 const n=E('div');n.innerHTML=html;
 // Keep each statement with its context. Inline emphasis is not a summary,
 // and a fixed word limit can leave a sentence ending in "and" or "because".
 const nodes=[...n.querySelectorAll('li,p,tr')].filter(x=>!x.parentElement.closest('li,p,tr'));
 return (nodes.length?nodes:[n]).map(x=>{
  const cells=x.matches('tr')?[...x.children].map(c=>clean(c.innerHTML)):null;
  const full=cells?cells.join(' — '):clean(x.innerHTML);
  return {html:cells?'<table><tbody>'+x.outerHTML+'</tbody></table>':x.innerHTML,text:full,label:full};
 }).filter(x=>x.text);
}
function pairs(html){
 const n=E('div');n.innerHTML=html;const out=[];
 const rows=[...n.querySelectorAll('tr')];for(const row of rows){const cells=[...row.querySelectorAll('td')];if(cells.length===2&&cells.every(c=>clean(c.innerHTML).length<160))out.push([clean(cells[0].innerHTML),clean(cells[1].innerHTML)])}
 for(const leaf of [...n.querySelectorAll('li,p')].filter(x=>!x.querySelector('li,p'))){const text=leaf.textContent;let end=0;
  for(let i=0;i<text.length;i++)if(text[i]==='('){let depth=1,j=i+1;for(;j<text.length&&depth;j++){if(text[j]==='(')depth++;if(text[j]===')')depth--}if(depth)break;const meaning=text.slice(i+1,j-1).trim();let term=text.slice(end,i).split(/[,;:]\s*/).at(-1).replace(/^\s*(?:and|More words|Learn the key words of this theme)\s*/i,'').trim();
   if(/[\p{Script=Arabic}\p{Script=Han}]/u.test(term)){const native=term.match(/[\p{Script=Arabic}\p{Script=Han}\p{M}\u2066-\u2069،؟，。！？\s]+$/u);if(native)term=native[0].trim()}
   if(term&&term.length<80&&term.split(/\s+/).length<=7&&meaning&&meaning.length<160&&!/^(?:use|listen|say|learn|read|write|then|to |for |with |the |a |an )/i.test(term)&&!/^\d/.test(term))out.push([term,meaning]);end=j;i=j-1;
  }
 }
 return out.filter((p,i)=>out.findIndex(q=>q[0]===p[0]&&q[1]===p[1])===i);
}
function presentation(unit,page){
 const anatomy=window.ictlAnatomy?.forUnit(unit,page);if(anatomy?.length)return {kind:'teaching',structures:anatomy,images:[],deck:[]};
 const teaching=(unit.teaching||[]).filter(d=>{const model=d.kind==='anatomy'?d:d.kind==='boardfig'?window.ictlAnatomy?.fromOps(d.ops,d.caption):null;return !model||ictlAnatomy.relevantToUnit(model,unit,page)});
 if(teaching.length)return {kind:'teaching',structures:teaching,images:[],deck:[]};
 const language=/^(?:french|german|arabic|mandarin|kiswahili|english)$/.test(ictlJssNotes.context(page).folder),galleries=unit.visuals.filter(v=>v.kind==='gallery').flatMap(v=>v.items||[]),images=galleries.filter((p,i)=>galleries.findIndex(x=>x.img===p.img)===i&&(!window.ictlAnatomy||ictlAnatomy.relevantToUnit(p.img,unit,page))),deck=language?pairs(unit.html):[];
 const vocabularyFirst=language&&deck.length>=2&&!page.visualSupport?.length&&/key words|phrases|words to learn|vocabulary|msamiati|greetings|introduc|salamu|utambulisho/i.test(page.title+' '+unit.title);
 return {kind:vocabularyFirst?'vocabulary':images.length?'gallery':deck.length>=2?'vocabulary':unit.visuals.some(v=>v.kind==='leaf')?'leaf':'concept',images,deck};
}
function render(page,view,api){
 const units=sections(page);if(!units.length)return null;
 let index=0,factIndex=0,disposed=false,paintKind=null;const seen=new Set();
 const root=E('section','scene silent-notes topic-workspace');root.dataset.state='paused';root.setAttribute('aria-label',page.title+' — topic explorer');
 const header=E('header','tw-heading');header.append(E('small','',(ictl.ctx.subject?.title||'Lesson')),E('h2','',ictlLessonTitle(page.title)));
 const layout=E('div','tw-layout'),outline=E('nav','tw-outline'),copy=E('article','sn-caption tw-copy'),kicker=E('span','sn-kicker','Key idea'),heading=E('h3'),body=E('div','sn-copy'),art=E('section','sn-picture tw-art');outline.setAttribute('aria-label','Lesson sections');body.dir='auto';body.setAttribute('aria-live','polite');copy.append(kicker,heading,body);layout.append(outline,copy,art);
 const footer=E('footer','sn-controls tw-controls'),read=B('Full notes',readAll,'tw-read'),reset=B('Start again',()=>{seen.clear();select(0)},'sn-replay'),status=E('span','sn-status');footer.append(reset,read,status);root.append(header,layout,footer);view.append(root);document.body.classList.add('notes-focus');const pageHeading=header.querySelector('h2');let headingSize=24;while(pageHeading.scrollHeight>44&&headingSize>18)pageHeading.style.fontSize=--headingSize+'px';
 const interaction=ictlJssInteractions?.install({root,page,picture:root,controls:footer,stop:()=>{},getBeat:()=>({caption:clean(units[index].html),visual:units[index].visuals.find(v=>v.kind==='gallery')||{kind:'none'}})});
 for(const [i,u]of units.entries()){const b=B(u.title,()=>select(i));b.dir='auto';b.setAttribute('aria-pressed','false');outline.append(b)}
 function chooseFact(facts,i){factIndex=i;heading.textContent=units[index].title;window.ictlTypeset?.(heading);body.innerHTML=facts[i].html;window.ictlTypeset?.(body);copy.scrollTop=0;art.querySelectorAll('.tw-fact-node').forEach((n,j)=>n.setAttribute('aria-pressed',String(j===i)))}
 function conceptMap(unit){
  const list=facts(unit.html),map=E('div','tw-concept-map'),label=E('strong','tw-map-centre',unit.title),nodes=E('div','tw-map-nodes');map.append(label,nodes);art.replaceChildren(map);
  list.forEach((f,i)=>{const b=B(f.label,()=>chooseFact(list,i),'tw-fact-node');b.dir='auto';b.title=f.text;b.setAttribute('aria-pressed',String(i===factIndex));nodes.append(b)});
  if(list.length>1){const instruction=E('p','tw-map-instruction','Select a point to read its explanation.');map.append(instruction)}
 }
 function vocabulary(unit,deck){
  const wrap=E('div','tw-vocabulary'),title=E('p','tw-vocab-instruction','Select an expression, then reveal the reading or meaning from the notes.'),grid=E('div','tw-vocab-grid'),detail=E('div','tw-vocab-detail');wrap.append(title,grid,detail);art.replaceChildren(wrap);let chosen=0;
  const show=i=>{chosen=i;grid.querySelectorAll('button').forEach((b,j)=>b.setAttribute('aria-pressed',String(i===j)));detail.replaceChildren();const front=E('strong','',deck[i][0]);front.dir='auto';const back=E('p','',deck[i][1]);back.dir='auto';back.hidden=true;const reveal=B('Reveal reading / meaning',()=>{back.hidden=!back.hidden;reveal.textContent=back.hidden?'Reveal reading / meaning':'Hide reading / meaning';reveal.setAttribute('aria-expanded',String(!back.hidden))});reveal.setAttribute('aria-expanded','false');detail.append(front,reveal,back)};
  deck.forEach((p,i)=>{const b=B(p[0],()=>show(i));b.dir='auto';b.setAttribute('aria-pressed','false');grid.append(b)});show(0);
 }
 function select(next){
  interaction?.close();root.querySelectorAll('.tw-notes').forEach(x=>x.remove());index=Math.max(0,Math.min(units.length-1,next));factIndex=0;seen.add(index);const unit=units[index];heading.textContent=unit.title;window.ictlTypeset?.(heading);body.innerHTML=unit.html;copy.scrollTop=0;window.ictlTypeset?.(body);
  outline.querySelectorAll('button').forEach((b,i)=>{b.setAttribute('aria-pressed',String(index===i));b.classList.toggle('seen',seen.has(i))});status.textContent=seen.size+' / '+units.length+' sections explored';root.dataset.section=index;art._imageResize?.disconnect();
  const mode=presentation(unit,page),{images,deck}=mode;
  if(mode.kind==='teaching')ictlTeachingStructures.render(art,mode.structures);
  else if(mode.kind==='gallery'){
   const selected=images.slice(0,1);paintKind=ictlSilentRenderer.paint(art,{kind:'gallery',items:selected},paintKind,page);
   if(images.length>1){const chooser=E('select','tw-image-select');chooser.setAttribute('aria-label','Choose a lesson illustration');images.forEach((p,i)=>{const opt=E('option','',p.label||ictlJssVisuals.assets[p.img]?.label||'Illustration '+(i+1));opt.value=i;chooser.append(opt)});chooser.onchange=()=>{art.querySelector('.sn-gallery')?.remove();paintKind=ictlSilentRenderer.paint(art,{kind:'gallery',items:[images[Number(chooser.value)]]},paintKind,page);art.append(chooser)};art.append(chooser)}
  }else if(mode.kind==='vocabulary')vocabulary(unit,deck);
  else if(mode.kind==='leaf')paintKind=ictlSilentRenderer.paint(art,{kind:'leaf'},paintKind,page);
  else conceptMap(unit);
 }
 function readAll(){const panel=E('section','tw-notes'),head=E('header');head.append(E('h3','','Complete lesson notes'),B('Back to card',()=>{panel.remove();read.focus()}));const content=E('div','tw-notes-body');for(const step of page.steps||[]){const section=E('section');section.innerHTML=step.t;content.append(section);if(step.teaching?.length)content.append(...ictlTeachingStructures.blocks(step.teaching))}panel.append(head,content);root.append(panel);window.ictlTypeset?.(content);head.querySelector('button').focus();panel.onkeydown=e=>{if(e.key==='Escape'){panel.remove();read.focus()}}}
 const observer=new MutationObserver(()=>{if(!root.isConnected)dispose()});observer.observe(view,{childList:true});function dispose(){if(disposed)return;disposed=true;observer.disconnect();art._imageResize?.disconnect();interaction?.dispose();document.body.classList.toggle('notes-focus',!!document.querySelector('.silent-notes,.pt-lesson,.model-lesson'))}
 select(0);return {advance(){if(index<units.length-1){select(index+1);return true}return false},back(){if(index>0)select(index-1);return true},destroy:dispose};
}
const base=kinds.npad;kinds.npad=(p,v,a)=>{
 const ctx=window.ictlJssNotes?.context(p),reference=ctx?.grade===9&&ctx?.folder==='pre-technical'&&/1-[123]$/.test(ctx.mod?.id||'');
 if(ictlJssNotes.isJss()&&!p.work&&!p.ptWalkthrough&&!p.learningModel&&!p.story?.beats?.length&&!reference){const result=render(p,v,a);if(result)return result}return base(p,v,a);
};
window.ictlTopicWorkspace={sections,facts,pairs,presentation,render};
})();
