// Paginate measured text without dropping source text or reducing its reading size.
(function(){
const selector='.kit .kp-text,.sn-caption>.sn-copy,.ml-text,.pt-explanation,.pt-notes-content,.gp-reading,.gp-source,.tw-notes-body,.ml-notes-body,.cf-working-text,.tw-map-nodes,.tw-vocab-detail,.teaching-reading';
const instances=new WeakMap(),live=new Set();
const E=(tag,cls)=>{const n=document.createElement(tag);n.className=cls;return n};
function tokens(root){
 const out=[];
 function visit(n,path){
  if(n.nodeType===3){for(const m of n.data.matchAll(/\S+\s*|\s+/gu))out.push({node:n,text:m[0],path});return;}
  if(n.nodeType!==1)return;
  if(n.matches('.mj,svg,img,input,button,select,textarea,tr,br,hr')){out.push({node:n,path});return;}
  if(!n.childNodes.length){out.push({node:n,path});return;}
  n.childNodes.forEach(child=>visit(child,[...path,n]));
  if(out.length&&n.matches('li,p,tr,h3,h4,blockquote'))out[out.length-1].blockEnd=true;
 }
 root.childNodes?.forEach(n=>visit(n,[]));return out;
}
function slice(root,list,a,b){
 const copy=root.cloneNode(false),parents=new Map([[root,copy]]);
 if(root.nodeType===1&&root.matches('button'))copy.addEventListener('click',()=>root.click());
 for(const token of list.slice(a,b)){
  let parent=copy;
  for(const ancestor of token.path){if(!parents.has(ancestor)){const child=ancestor.cloneNode(false);parent.append(child);parents.set(ancestor,child)}parent=parents.get(ancestor);}
  const child=token.text!==undefined?document.createTextNode(token.text):token.node.cloneNode(true);
  if(token.node.nodeType===1&&token.node.matches('input')){child._cfOriginal=token.node;child.addEventListener('change',()=>{token.node.checked=child.checked;token.node.value=child.value;token.node.dispatchEvent(new Event('change',{bubbles:true}))});}
  parent.append(child);
 }
 return copy;
}
function install(node){
 if(!node.isConnected||node.clientHeight<40)return null;
 const previous=instances.get(node);
 if(previous&&previous.viewport.parentNode===node)return previous;
 previous?.destroy();
 const checklist=node.matches('.gp-reading')?node.querySelector('.gp-points'):null;
 const original=[...(checklist||node).childNodes].filter(n=>n.nodeType!==3||n.data.trim()),viewport=E('div','cf-viewport'),sheet=checklist||E('div','cf-sheet'),counter=E('div','cf-page');sheet.classList.add('cf-sheet');
 viewport.append(sheet);node.replaceChildren(viewport,counter);node.classList.add('cf-paged');
 let pages=[],index=0,busy=false,last='',initialized=false;
 const fits=()=>sheet.scrollHeight<=viewport.clientHeight+1&&sheet.scrollWidth<=viewport.clientWidth+1;
 const show=()=>{sheet.replaceChildren(...(pages[index]||[]));for(const input of sheet.querySelectorAll('input'))if(input._cfOriginal)input.checked=input._cfOriginal.checked;counter.textContent=pages.length>1?'Part '+(index+1)+' of '+pages.length+' · use the lesson arrows':'';counter.setAttribute('aria-label',counter.textContent);node.dataset.cardPart=String(index+1);node.dataset.cardParts=String(pages.length);};
 function reflow(force=false){
  if(busy||!node.isConnected||viewport.parentNode!==node||viewport.clientHeight<30)return;
  const key=[viewport.clientWidth,viewport.clientHeight,getComputedStyle(node).fontSize,getComputedStyle(node).lineHeight].join(':');if(!force&&key===last)return;last=key;busy=true;
  if(node.classList.contains('teaching-reading'))for(const child of original)if(child.nodeType===1&&child.matches('.teaching-figure'))child.style.height=Math.max(60,viewport.clientHeight-1)+'px';
  const old=index;pages=[];let current=[];sheet.replaceChildren();
  const finish=()=>{if(current.length){pages.push(current);current=[];sheet.replaceChildren()}};
  for(const child of original){
   sheet.append(child);if(fits()){current.push(child);continue;}child.remove();finish();sheet.append(child);
   if(fits()){current.push(child);continue;}
   child.remove();
   // Split oversized prose at word boundaries while retaining markup and atomic formulas.
   if(child.nodeType===3){const p=document.createElement('span');p.append(child.cloneNode());split(p)}
   else split(child);
  }
  finish();if(!pages.length)pages=[[]];index=Math.min(old,pages.length-1);if(!initialized){const focus=pages.findIndex(nodes=>nodes.some(n=>n.nodeType===1&&n.dataset.initialFocus==='true'));if(focus>=0)index=focus;initialized=true;}show();busy=false;
  function split(child){
   const list=tokens(child);if(!list.length){sheet.append(child);current.push(child);finish();return;}
   const blockCuts=list.flatMap((t,i)=>t.blockEnd?[i+1]:[]),sentenceCuts=[];
   if(window.Intl?.Segmenter){
    const text=list.map(t=>t.text??t.node.textContent).join(''),ends=[...new Intl.Segmenter(undefined,{granularity:'sentence'}).segment(text)].map(s=>s.index+s.segment.length);let offset=0;
    list.forEach((t,i)=>{offset+=(t.text??t.node.textContent).length;if(ends.includes(offset))sentenceCuts.push(i+1)});
   }
   for(let start=0;start<list.length;){
    let low=start+1,high=list.length,best=start;
    while(low<=high){const end=(low+high)>>1;sheet.replaceChildren(slice(child,list,start,end));if(fits()){best=end;low=end+1}else high=end-1;}
    if(best===start)best=start+1;
    // Prefer a complete bullet/paragraph, then a complete sentence. A truly
    // oversized sentence still continues on a numbered part without losing words.
    best=blockCuts.filter(end=>end>start&&end<=best).at(-1)||sentenceCuts.filter(end=>end>start&&end<=best).at(-1)||best;
    const part=slice(child,list,start,best);sheet.replaceChildren(part);current=[part];finish();start=best;
   }
  }
 }
 const pager={node,viewport,get pages(){return pages},get index(){return index},get sourceText(){return original.map(n=>n.textContent).join('')},reflow,move(direction){const next=index+direction;if(next<0||next>=pages.length)return false;index=next;show();return true},destroy(){resize.disconnect();live.delete(pager)}};
 const resize=new ResizeObserver(()=>reflow());instances.set(node,pager);live.add(pager);reflow(true);resize.observe(node);return pager;
}
function scan(view){
 for(const pager of live)if(!pager.node.isConnected||pager.viewport.parentNode!==pager.node)pager.destroy();
 for(const work of view.querySelectorAll('.sn-working'))if(!work.querySelector('.cf-working-text')){const text=E('div','cf-working-text');for(const n of [...work.children])if(!n.matches('.sn-working-title,.sn-working-diagram'))text.append(n);work.append(text);}
 for(const list of view.querySelectorAll('.gp-task>.gp-points')){const wrap=E('div','gp-reading');list.before(wrap);wrap.append(list);}
 for(const node of view.querySelectorAll(selector))install(node);
}
function move(view,direction){scan(view);const modal=view.querySelector('.tw-notes,.ml-notes,.pt-notes-panel');let moved=false;for(const pager of live)if(view.contains(pager.node)&&(!modal||modal.contains(pager.node))&&pager.node.getClientRects().length)moved=pager.move(direction)||moved;return moved;}
window.ictlCardFit={scan,refresh(node){const p=instances.get(node);if(p&&p.viewport.parentNode===node)p.reflow(true);else install(node)},pagers(view){return [...live].filter(p=>view.contains(p.node))}};
for(const kind of ['npad','board']){const base=kinds[kind];kinds[kind]=(p,v,a)=>{const result=base(p,v,a);if(!v.querySelector('.silent-notes,.model-lesson,.pt-lesson,.kit'))return result;scan(v);return {...result,advance(){if(move(v,1))return true;return result?.advance?.()||false},back(){if(move(v,-1))return true;return result?.back?.()||false}}};}
const view=document.getElementById('view');let pending=false;new MutationObserver(()=>{if(!pending){pending=true;queueMicrotask(()=>{pending=false;scan(view)})}}).observe(view,{childList:true,subtree:true});
document.getElementById('t-font')?.addEventListener('click',()=>requestAnimationFrame(()=>{for(const p of live)p.reflow(true)}));
})();
