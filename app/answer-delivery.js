// Choose an answer format from the task, not from its subject alone.
(function(){
 const plain=value=>{const n=document.createElement('div');n.innerHTML=value||'';n.querySelectorAll('p,div,li,tr,td,th,h1,h2,h3,h4,h5,h6,ul,ol').forEach(e=>e.append(document.createTextNode(' ')));n.querySelectorAll('br').forEach(e=>e.replaceWith(' '));return n.textContent.replace(/\s+/g,' ').trim();};
 function question(page){
  const node=document.createElement('div');
  node.innerHTML=page.steps?.[0]?.t||'';
  const lines=[...node.querySelectorAll('.wk-q > span')].map(line=>line.textContent.trim()).filter(Boolean);
  return page.guidedPractice?.goal||lines.join(' ')||plain(node.querySelector('.wk-q')?.innerHTML||node.innerHTML).replace(/^(?:Question|Swali)\s*/i,'');
 }
 function mode(page){
  if(!page.work)return 'lesson';
  const explicit=page.answerDelivery||page.work.delivery;if(['direct','steps'].includes(explicit))return explicit;
  const q=question(page).replace(/\((?:\d+\s*marks?|alama\s*\d+)\)/gi,''),lines=(page.work.steps||[]).map(s=>plain(s.line)),text=[q,...lines].join(' ');
  // Word problems and numerical work in science/business still need working.
  const numeric=lines.filter(s=>/\d/.test(s)&&/[=+×÷√∛]|\\f\{|\d\s*[-−*/^]\s*\d/.test(s)).length;
  const calculation=/\b(calculate|compute|work out|evaluate|simplify|solve|convert|round|factorise|factorize|find|determine|express|expand|arrange|order|estimate|subtract|multiply|divide|add|plot|represent|prove|prime factors?|highest common factor|lowest common multiple|tafuta thamani|kokotoa|hesabu)\b/i.test(q);
  const quantity=/\bhow (?:many|much|long|far)|\bwhat\b.*\b(?:cost|total|area|volume|difference|distance)\b/i.test(q);
  if(numeric>=2||numeric>0&&quantity||calculation&&/\d|[=×÷√∛]|\\f\{|\b[xyz]\b/.test(text))return 'steps';
  // Definitions, naming, translation and factual lists are answers, even if
  // their old scaffolding says "read", "identify" or "write".
  const practical=/\b(draw|construct|bisect|measure|prepare|cook|plant|sew|stitch|assemble|install|operate|repair|perform|wash|clean|resuscitat\w*|first aid|chora|pima|panda|shona|pika)\b/i;
  const method=/\b(how (?:do|does|can|would|should|to)|steps|procedure|method|process|instructions|sequence|hatua|jinsi)\b/i.test(q)||/^(?:draw|construct|bisect|prepare|cook|plant|sew|assemble|install|perform|chora|pima|shona|pika)\b/i.test(q);
  if(method&&practical.test(text)&&lines.length>1)return 'steps';
  if(page.guidedPractice?.mode==='actions'&&lines.filter(s=>/^(?:draw|construct|measure|prepare|cook|plant|sew|stitch|assemble|install|wash|clean|chora|pima|panda|shona|pika)\b/i.test(s)).length>=2)return 'steps';
  return 'direct';
 }
 function answer(page){return page.work?.answer||'<p>'+esc((page.work?.steps||[]).map(s=>plain(s.line)).join(' '))+'</p>';}
 function details(page){
  if(page.work?.answerComplete||/class=["'][^"']*\bcomplete-answer\b/.test(page.work?.answer||''))return '';
  const result=plain(answer(page)).toLowerCase(),seen=new Set(),items=[];
  const keep=value=>{const key=plain(value).toLowerCase();if(!key||result.includes(key)||seen.has(key))return '';seen.add(key);return value;};
  for(const step of page.work?.steps||[]){const line=keep(step.line),why=/^(?:text|heading|pictures?|use|why|effects?|reasons?)\.?$/i.test(plain(step.why||''))?'':keep(step.why);if(line||why)items.push('<li>'+(line?'<div class="answer-fact">'+line+'</div>':'')+(why?'<div class="answer-reason">'+why+'</div>':'')+'</li>');}
  return items.join('');
 }
 const examples=ctx=>(ctx.topic?.items||[]).flatMap(i=>i.pages||[]).filter(p=>p.work);
 const normal=s=>plain(s).toLowerCase().replace(/\s+/g,' ').replace(/[.!?]+$/,'').trim();
 function board(page,ctx){
  if(!/worked examples|mifano/i.test(page.title||'')&&!page.practiceDelivery)return page;
  const works=examples(ctx);if(!works.length)return page;
  const groups=[];let current=null;
  for(const beat of page.beats){const match=/^(?:Worked example|Mfano|Guided practice|Jizoeze)\s+(\d+)\./i.exec(beat.say||'');if(match){current={n:+match[1],beats:[]};groups.push(current);}if(current)current.beats.push(beat);else groups.push({beats:[beat]});}
  let changed=false;const beats=groups.flatMap(group=>{
   const work=works[group.n-1];if(!work||mode(work)!=='direct')return group.beats;
   const q=normal(question(work)),intros=[group.beats[0].say,group.beats[0].full].map(normal);
   if(!q||!intros.some(intro=>intro.includes(q)))return group.beats; // Never attach another example's answer.
   changed=true;const sw=ctx.folder==='kiswahili',label=sw?'Jibu':'Answer';
   const first={...group.beats[0],say:question(work),full:question(work),clear:true,answerDelivery:'direct',ops:group.beats[0].ops.map(o=>o.o==='w'&&o.y<110?{...o,t:sw?'Swali':'Question'}:o)};
   // Keep authored geometry and its labels together. These are illustrations,
   // not mandatory reasoning steps, and no source drawing is discarded.
   // Answer callout rectangles are text decoration, not teaching diagrams.
   // Keeping them as illustrations used to replay the old short answer before
   // the new answer screen and discard the useful explanations between them.
   const isFigure=b=>{
    const ops=b.ops||[],text=[b.say,b.full,...ops.filter(o=>o.o==='w').map(o=>o.t)].join(' ');
    const summary=/^(?:So the answer is|Answer\s*[:.]|Jibu\s*[:.])/i.test(plain(b.full||b.say||''))||ops.some(o=>o.o==='w'&&/^(?:Answer|Jibu)\s*:/i.test(o.t||''));
    if(summary&&ops.every(o=>['w','bx','ln'].includes(o.o)))return false;
    return ops.some(o=>!['w','im'].includes(o.o)&&!(o.o==='ln'&&Math.max(o.a?.[1]||o.y||0,o.b?.[1]||o.y2||0)<110));
   };
   const figureSources=group.beats.slice(1).filter(isFigure);
   const figures=figureSources.map(b=>({...b,answerDelivery:'direct',say:(b.full||b.say||'').replace(/^(?:Step|Hatua(?: ya)?)\s*\d+[.:]?\s*/i,''),full:(b.full||b.say||'').replace(/^(?:Step|Hatua(?: ya)?)\s*\d+[.:]?\s*/i,''),ops:b.ops.map(o=>o.o==='w'&&o.y<110&&/step|hatua/i.test(o.t)?{...o,t:sw?'Kielelezo':'Diagram'}:o)}));
   const images=[...new Map(group.beats.flatMap(b=>b.ops.filter(o=>o.o==='im')).map(o=>[o.src,o])).values()];
   const responses=ictlWordAnswers.frames(work,{answer,details,question},{label,images});
   first.answerRole='question';first.answerSourceIndex=page.beats.indexOf(group.beats[0]);
   figures.forEach((b,i)=>{b.answerRole='illustration';b.answerSourceIndex=page.beats.indexOf(figureSources[i]);});
   responses.forEach(b=>{b.answerFor=group.n;b.answerRole='answer';b.answerSourceIndex=page.beats.indexOf(group.beats.at(-1));});
   return [first,...figures,...responses];
  });return changed?{...page,beats}:page;
 }
 function revision(block,ctx){
  // A sheet may pass through more than one shared adapter. Keep the answer
  // and its explanation as siblings instead of nesting the previous result.
  if(block.answerDelivery==='direct'&&/class=["']rv-answer-main["']/.test(block.a||''))return;
  const q=normal((block.q||[]).join(' ')),source=examples(ctx).find(p=>normal(question(p))===q),page=source||{steps:[{t:'<div class="wk-q"><span>'+esc((block.q||[]).join(' '))+'</span></div>'}],work:{answer:block.a,steps:(block.steps||[]).map(s=>({line:s[0],why:s[1]}))}};
  if(mode(page)!=='direct')return;
  block.answerDelivery='direct';block.steps=[];block.isPractice=false;
  // Use the same complete factual groups as Watch and Learn. A short answer
  // stub must not be the only visible response while its facts stay collapsed.
  if(window.ictlWordAnswers?.html){
   block.a='<div class="rv-answer-main">'+ictlWordAnswers.html(page,{answer})+'</div>';
   block.answerLayout='points';
  }else{
   block.a='<div class="rv-answer-main">'+(source?answer(source):block.a)+'</div>';
   const more=details(page);if(more)block.a+='<details class="rv-answer-explanation"><summary>Explanation</summary><ul>'+more+'</ul></details>';
  }
 }
 const problem=p=>mode({answerDelivery:p.answerDelivery,steps:[{t:'<div class="wk-q"><span>'+esc(p.q||'')+'</span></div>'}],work:{answer:p.a?.[0]||'',steps:(p.work||[]).map(line=>({line}))}});
 window.ictlAnswerDelivery={mode,question,answer,details,plain,examples,board,revision,problem};
})();
