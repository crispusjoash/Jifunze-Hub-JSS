// Share authored, image-relative part targets across boards, revision and explorers.
(function(){
 const models=window.ICTL_PART_ANCHORS||{},normal=s=>String(s||'').replace(/<[^>]*>/g,' ').replace(/^\s*\d+[.)]?\s+/,'').toLocaleLowerCase().replace(/[^\p{L}\p{N}]+/gu,'');
 const pointFor=(model,text)=>model?.points.find(p=>normal(p.label)===normal(text));
 function imageRect(op,model){const width=Math.min(op.w,op.h/model.aspect),height=width*model.aspect;return{x:op.x+(op.w-width)/2,y:op.y+(op.h-height)/2,width,height};}
 function expand(ops,title=''){
  if(ops.some(op=>op.partPointer))return ops;
  const images=ops.filter(o=>o.o==='im'),matches=[];
  for(const op of ops){if(op.o!=='w'||op.y<110)continue;const found=images.flatMap(image=>{const model=models[image.src],point=pointFor(model,op.t);return point?[{image,model,point,op}]:[]});if(found.length===1)matches.push(found[0]);}
  if(!matches.length)return ops;
  const replacements=new Map(),updatedImages=new Map();
  for(const image of images){const items=matches.filter(m=>m.image===image);if(!items.length)continue;const model=items[0].model,next={...image,src:model.image};updatedImages.set(image,next);const rect=imageRect(next,model);
   const sorted=[...items].sort((a,b)=>a.point.y-b.point.y||a.point.x-b.point.x),first=160,gap=Math.min(62,320/Math.max(1,sorted.length-1));
   sorted.forEach((item,index)=>{const op=item.op,label=item.point.label,x=op.x,y=items.length>1?first+index*gap:op.y,s=Math.min(op.s||42,Math.max(24,900/label.length));const text={...op,t:label,y,s,partLabelSource:op.t};
    const b=[rect.x+item.point.x*rect.width,rect.y+item.point.y*rect.height],a=[x-16,y-s*.28];
    const existing=ops.some(o=>o.o==='ar'&&o.b&&Math.hypot(o.b[0]-b[0],o.b[1]-b[1])<6);
    replacements.set(op,existing?[text]:[text,{o:'ar',a,b,c:op.c||'yellow',width:2.5,partPointer:{image:model.image,label,x:item.point.x,y:item.point.y}}]);
   });
  }
  return ops.flatMap(op=>replacements.get(op)||[updatedImages.get(op)||op]);
 }
 function board(page){let changed=false;const groups=[];for(const beat of page.beats){if(!groups.length||beat.clear)groups.push([]);groups.at(-1).push(beat);}const beats=groups.flatMap(group=>{const all=group.flatMap(b=>b.ops),expanded=expand(all,page.title);if(expanded===all)return group;changed=true;const byOriginal=new Map();let index=0;for(const op of all){const list=[];const current=expanded[index++];list.push(current);if(expanded[index]?.partPointer)list.push(expanded[index++]);byOriginal.set(op,list);}return group.map(b=>({...b,ops:b.ops.flatMap(op=>byOriginal.get(op))}));});return changed?{...page,beats}:page;}
 function labelled(block){const model=models[block.img];if(!model)return block;return {...block,img:model.image,labels:block.labels.map(l=>{const point=pointFor(model,l.t);return point?{...l,x:point.x,y:point.y}:l;})};}
 function explorer(page){const model=models[page.img];if(!model||!page.points)return page;return {...page,img:model.image,points:page.points.map(p=>{const point=pointFor(model,p.label);return point?{...p,x:point.x,y:point.y}:p;})};}
 let sequence=0;const live=new Map();
 function decorateRevision(figure,original){if(live.has(figure))return;const data=labelled(original),photo=figure.querySelector('.rv-labbox>img'),legend=[...figure.querySelectorAll('.rv-leg>li')];if(!photo||!legend.length)return;
  const ns='http://www.w3.org/2000/svg',svg=document.createElementNS(ns,'svg'),id='part-arrow-'+(++sequence);svg.classList.add('rv-part-pointers');svg.setAttribute('aria-hidden','true');figure.append(svg);
  const draw=()=>{if(!photo.complete||!photo.naturalWidth)return;const f=figure.getBoundingClientRect(),p=photo.getBoundingClientRect(),scale=f.width/figure.clientWidth||1;svg.setAttribute('viewBox',`0 0 ${figure.clientWidth} ${figure.clientHeight}`);let html=`<defs><marker id="${id}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10Z" fill="#6b388f"/></marker></defs>`;
   data.labels.forEach((label,i)=>{const row=legend[i]?.getBoundingClientRect();if(!row)return;const x=(p.left-f.left+label.x*p.width)/scale,y=(p.top-f.top+label.y*p.height)/scale,a=(row.left-f.left-10)/scale,b=(row.top-f.top+Math.min(row.height,22)/2)/scale;const d=`M${a} ${b}L${x} ${y}`;html+=`<path d="${d}" fill="none" stroke="white" stroke-width="5"/><path d="${d}" fill="none" stroke="#6b388f" stroke-width="1.8" marker-end="url(#${id})"/>`;});svg.innerHTML=html;figure.dataset.pointers=String(data.labels.length);
  };
  const observer=new ResizeObserver(draw);observer.observe(figure);photo.addEventListener('load',draw);live.set(figure,{observer,photo,draw});requestAnimationFrame(draw);
 }
 const view=document.getElementById('view');new MutationObserver(()=>{for(const [figure,state]of live)if(!figure.isConnected){state.observer.disconnect();state.photo.removeEventListener('load',state.draw);live.delete(figure);}}).observe(view,{childList:true});
 window.ictlParts={models,expand,board,labelled,explorer,decorateRevision};
 const base=kinds.explorer;if(base)kinds.explorer=(p,v,a)=>base(explorer(p),v,a);
})();
