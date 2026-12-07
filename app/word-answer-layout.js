// Structured reading layout for factual answers. Numerical working is handled
// by the existing worked-example player.
(function(){
 const text=html=>{const n=document.createElement('div');n.innerHTML=html||'';n.querySelectorAll('p,div,li,tr,td,th,h1,h2,h3,h4,h5,h6').forEach(e=>e.append(document.createTextNode(' ')));n.querySelectorAll('br').forEach(e=>e.replaceWith(' '));return n.textContent.replace(/\s+/g,' ').trim();};
 const role=value=>/^(?:text|heading|pictures?|use|why|effects?|reasons?|challenges?|fix(?:es)?)\.?$/i.test(text(value));
 const key=value=>text(value).toLocaleLowerCase().replace(/[,:;]/g,' ').replace(/[.!?]+$/,'').replace(/\s+/g,' ').trim();
 function covered(value,other){const term=key(value);return !!term&&(' '+key(other)+' ').includes(' '+term+' ');}
 const sentences=value=>value.length>180&&typeof Intl.Segmenter==='function'?[...new Intl.Segmenter(undefined,{granularity:'sentence'}).segment(value)].map(s=>s.segment.trim()).filter(Boolean):[value];
 function groups(page,api){
  const html=api.answer(page),dom=document.createElement('div');dom.innerHTML=html;const result=[];let current={heading:'',items:[]};
  function visit(parent){for(const n of parent.children){if(/^H[1-6]$/.test(n.tagName)){if(current.items.length)result.push(current);current={heading:n.textContent.trim(),items:[]};}else if(['UL','OL'].includes(n.tagName)){for(const li of n.children)if(text(li.innerHTML))current.items.push(text(li.innerHTML));}else if([...n.children].some(c=>/^(?:DIV|SECTION|P|UL|OL|H[1-6])$/.test(c.tagName)))visit(n);else if(text(n.innerHTML))current.items.push(text(n.innerHTML));}}
  if(dom.querySelector('ul,ol,h3,h4,h5,h6')){visit(dom);if(current.items.length)result.push(current);if(result.length)return result;}
  const main=text(html),facts=[];
  if(page.work?.answerComplete||dom.querySelector('.complete-answer'))return [{heading:'',items:sentences(main).filter(Boolean)}];
  for(const step of page.work?.steps||[]){const line=text(step.line),why=role(step.why)?'':text(step.why);if(line&&!facts.some(x=>x===line)&&!covered(line,main))facts.push(line+(why&&!covered(why,line+' '+main)?' — '+why:''));else if(why&&!covered(why,main))facts.push(why);}
  const labelled=facts.map(f=>/^([^:]{2,55}):\s*(.+)$/.exec(f));
  if(facts.length>1&&labelled.every(Boolean)&&covered(main,facts.join(' ')))return labelled.map(m=>({heading:m[1],items:/causes?|consequences?|effects?|examples?|types?|reasons?|features?|benefits?|advantages?|disadvantages?|uses?/i.test(m[1])?m[2].split(/;\s*|,\s+(?!\d{3}\b)/).filter(Boolean):[m[2]]}));
  const summaryOnly=facts.length&&(/\b(?:listed|shown|given|mentioned)\s+(?:above|below)\b|\b(?:as above|see above)\b/i.test(main)||/^each (?:one )?has limits[.!]?$/i.test(main));
  const items=[];if(main&&!summaryOnly&&!covered(main,facts.join(' ')))items.push(...sentences(main));items.push(...facts);
  if(!items.length&&main)items.push(main);return [{heading:'',items}];
 }
 function html(page,api){
  const original=api.answer(page),dom=document.createElement('div');dom.innerHTML=original;
  // Preserve authored tables and figures instead of flattening them into text.
  if(dom.querySelector('table,figure,svg'))return '<div class="complete-answer">'+original+'</div>';
  const sections=groups(page,api),point=value=>{const match=/^([^:]{1,55}):\s*(.+)$/.exec(value);return match?'<strong>'+esc(match[1])+':</strong> '+esc(match[2]):esc(value);};
  const result=sections.filter(s=>s.items.length).map(s=>(s.heading?'<h4>'+esc(s.heading)+'</h4>':'')+(s.items.length>1?'<ul class="word-answer-points">'+s.items.map(value=>'<li>'+point(value)+'</li>').join('')+'</ul>':'<p>'+point(s.items[0])+'</p>')).join('');
  return '<div class="complete-answer">'+(result||original)+'</div>';
 }
 function frames(page,api,{label='Answer',images=[]}={}){
  const sections=groups(page,api),canvas=document.createElement('canvas'),g=canvas.getContext('2d'),result=[];
  const font='"Kalam","Chalkboard SE","Segoe Print","Microsoft YaHei","Noto Sans SC","PingFang SC",cursive';
  function wrap(value,width,size){g.font='bold '+size+'px '+font;const lines=[];let line='';for(const word of value.split(/\s+/)){if(line&&g.measureText(line+' '+word).width>width){lines.push(line);line='';}if(g.measureText(word).width>width){const glyphs=typeof Intl.Segmenter==='function'?[...new Intl.Segmenter(undefined,{granularity:'grapheme'}).segment(word)].map(s=>s.segment):Array.from(word);for(const glyph of glyphs){if(line&&g.measureText(line+glyph).width>width){lines.push(line);line='';}line+=glyph;}}else line+=(line?' ':'')+word;}if(line)lines.push(line);return lines;}
  function make(section,continued=false){const ops=[{o:'w',t:label+(continued?' (continued)':''),x:60,y:74,s:46,c:'yellow'}],head=section.heading?wrap(section.heading,width,32):[];head.forEach((line,i)=>ops.push({o:'w',t:line,x:60,y:128+i*38,s:32,c:'cyan'}));return {say:'',full:'',ops,clear:true,answerDelivery:'direct',answerLayout:'points',heading:section.heading,bodyY:head.length?183+(head.length-1)*38:145};}
  function addImages(frame){frame.ops.push(...images.map((o,j)=>({...o,x:950,y:110+j*300/Math.max(1,images.length),w:250,h:280/Math.max(1,images.length)})));}
  const width=images.length?800:1120;
  for(const section of sections){let frame=make(section),y=frame.bodyY,spoken=[];
   for(const item of section.items){const lines=wrap(item,width-30,30);let first=true;
    for(const line of lines){if(y>454){frame.say=frame.full=(section.heading?section.heading+'. ':'')+spoken.join(' ');addImages(frame);result.push(frame);frame=make(section,true);y=frame.bodyY;spoken=[];}if(first){frame.ops.push({o:'w',t:'•',x:60,y,s:30,c:'cyan'});first=false;}frame.ops.push({o:'w',t:line,x:90,y,s:30,c:'white'});y+=41;spoken.push(line);}y+=14;
   }
   if(spoken.length){frame.say=frame.full=(section.heading?section.heading+'. ':'')+spoken.join(' ');addImages(frame);result.push(frame);}
  }
  return result;
 }
 window.ictlWordAnswers={groups,html,frames,role};
})();
