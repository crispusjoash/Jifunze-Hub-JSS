(function(){
const E=(tag,cls,text)=>{const n=document.createElement(tag);if(cls)n.className=cls;if(text!==undefined)n.textContent=text;return n};
function figure(data,width=440,height=300){const anatomy=data.kind==='anatomy'?data:window.ictlAnatomy?.fromOps(data.ops,data.caption);if(anatomy)return ictlAnatomy.figure(anatomy,width,height);const f=E('figure','teaching-figure'),img=new Image();img.alt=data.caption||'Lesson diagram';f.setAttribute('aria-busy','true');f.append(img,E('figcaption','',data.caption||''));ictlBoardFigureReady(window.ictlParts?.expand(data.ops,data.caption)||data.ops).then(src=>{img.src=src;f.dataset.ready='true';f.removeAttribute('aria-busy');}).catch(error=>{f.dataset.error=error.message;f.removeAttribute('aria-busy');f.append(E('p','diagram-error','Diagram could not load. Please reopen this lesson.'));console.error(error.message);});return f;}
function table(data,rows,start=0){const table=E('table','teaching-table');if(data.cols?.length){const head=E('thead'),tr=E('tr');data.cols.forEach(c=>{const th=E('th','',c);th.dir='auto';tr.append(th)});head.append(tr);table.append(head)}const body=E('tbody');rows.forEach((row,index)=>{const tr=E('tr');if(data.hl?.row===start+index)tr.classList.add('teaching-highlight');row.forEach(c=>{const td=E('td','',c);td.dir='auto';tr.append(td)});body.append(tr)});table.append(body);return table;}
function blocks(structures,width=760,height=300){
 const reading=E('div');
 for(const data of structures){
  if(data.kind==='boardfig'||data.kind==='anatomy'){reading.append(figure(data,width,height));continue;}
  const g=document.createElement('canvas').getContext('2d');g.font='500 16px "Segoe UI"';const n=data.cols?.length||data.rows[0]?.length||0;
  const weights=Array.from({length:n},(_,col)=>Math.max(34,...[data.cols?.[col]||'',...data.rows.map(r=>r[col])].map(value=>{const s=String(value);return Math.min(160,Math.max(...s.split(/\s+/).map(w=>g.measureText(w).width))+16)})));
  const groups=[];let group=[0],used=weights[0]||0;
  for(let col=1;col<n;col++){if(group.length>1&&used+weights[col]>Math.max(200,width)){groups.push(group);group=[0];used=weights[0]}group.push(col);used+=weights[col]}if(group.length)groups.push(group);
  const probe=E('div','cf-sheet teaching-measure');probe.style.cssText='position:fixed;left:-10000px;top:0;width:'+Math.max(100,width)+'px;visibility:hidden;font:400 16px "Segoe UI",sans-serif';document.body.append(probe);
  for(const columns of groups){const shown={...data,cols:data.cols?.length?columns.map(c=>data.cols[c]):[],rows:data.rows.map(r=>columns.map(c=>r[c]))};
   for(let i=0;i<shown.rows.length;){
    const make=end=>{const section=E('section','teaching-page');section.append(E('h4','',data.caption||'Lesson table'));const range=[];if(groups.length>1)range.push('Columns '+columns.slice(1).map(c=>data.cols?.[c]||c).join(', '));if(shown.rows.length>1)range.push('Rows '+(i+1)+'–'+end+' of '+shown.rows.length);if(range.length)section.append(E('p','teaching-range',range.join(' · ')));const t=table(shown,shown.rows.slice(i,end),i),cg=E('colgroup'),total=columns.reduce((sum,c)=>sum+weights[c],0);columns.forEach(c=>{const col=E('col');col.style.width=(100*weights[c]/total)+'%';cg.append(col)});t.prepend(cg);t.style.tableLayout='fixed';section.append(t);return section;};
    let low=i+1,high=shown.rows.length,best=i+1;
    while(low<=high){const end=(low+high)>>1;probe.replaceChildren(make(end));if(probe.scrollHeight<=Math.max(90,height-62)){best=end;low=end+1}else high=end-1;}
    const part=make(best);if(data.hl?.row>=i&&data.hl.row<best)part.dataset.initialFocus='true';reading.append(part);i=best;
   }
  }
  probe.remove();
 }
 return [...reading.children];
}
function render(host,structures){const reading=E('div','teaching-reading');reading.append(...blocks(structures,host.clientWidth-34,host.clientHeight));host.replaceChildren(reading);window.ictlTypeset?.(reading);return reading;}
const revisionNotes = kinds.revnotes;
kinds.revnotes = (page, view, answers) => {
 const result = revisionNotes(page, view, answers);
 const sections = view.querySelectorAll('.rv-sec');
 (page.sections || []).forEach((section, index) => {
  const sectionView = sections[index];
  if (!sectionView) return;
  const examples = sectionView.querySelectorAll('.rv-wk');
  for (const block of section.b || []) {
   if (block.k === 'boardfig') sectionView.append(figure({ops: block.ops, caption: block.cap}));
   if (block.k !== 'wk' || !block.referenceTeaching?.length) continue;
   const example = examples[Math.max(0, (block.n || 1) - 1)];
   if (!example) continue;
   for (const data of block.referenceTeaching) {
    if (data.kind === 'boardfig') example.append(figure(data));
    if (data.kind === 'table') {
     const reference = table(data, data.rows);
     if (data.caption) reference.createCaption().textContent = data.caption;
     example.append(reference);
    }
   }
  }
 });
 return result;
};
window.ictlTeachingStructures={render,figure,table,blocks};
// Reference data sits beside the question. It opens no separate activity and
// does not highlight the answer cell.
const question=window.buildQuestion;window.buildQuestion=(q,label,options)=>{
 const result=question(q,label,options);if(!q.referenceTeaching?.length)return result;
 result.root.classList.add('quiz-with-table');const panel=E('section','quiz-table-reference');panel.setAttribute('aria-label','Reference table for this question');
 for(const data of q.referenceTeaching){panel.append(E('h3','',data.caption||'Reference table'),table({...data,hl:undefined},data.rows));}
 result.root.append(panel);window.ictlTypeset?.(panel);requestAnimationFrame(()=>{if(result.root.isConnected){const card=result.root.querySelector('.qcard'),choices=result.root.querySelector('.opts');if(card&&choices)choices.style.top=(card.offsetTop+card.offsetHeight+14)+'px';}});return result;
};
})();
