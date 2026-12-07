// Flexible reading surfaces; coordinate-based games retain one uniform scale.
(function(){
 const view=document.getElementById('view'),frame=document.getElementById('frame');
 const modern='.map,.reading-card,.kit,.silent-notes,.model-lesson,.pt-lesson,.topic-workspace,.revscene,.bd2,.quiz,.result,.sv2,.fluid-activity';
 const coordinateMenus=new WeakMap(),quizObservers=new Map();let pending=false;
 function quizLayout(quiz){
  if (quiz.classList.contains('kcpe-question')) return;
  const card=quiz.querySelector('.qcard');if(!card)return;
  const top=Math.max(112,card.offsetTop+card.offsetHeight+12),submit=quiz.querySelector('.submit');
  quiz.classList.remove('quiz-compact-options');
  for(const answers of quiz.querySelectorAll('.opts,.tiles,.fillq'))answers.style.top=top+'px';
  const opts=quiz.querySelector('.opts');
  if(opts){const required=[...opts.children].reduce((n,e)=>n+e.offsetHeight+10,0),available=quiz.clientHeight-top-(submit?.offsetHeight||40)-12;if(required>available)quiz.classList.add('quiz-compact-options');}
  const tiles=quiz.querySelector('.tiles');
  if(tiles){
   const available=Math.max(44,quiz.clientHeight-top-(submit?.offsetHeight||40)-12),count=tiles.children.length,target=parseFloat(getComputedStyle(frame).getPropertyValue('--touch-target'))||44;
   let columns=tiles.classList.contains('three')?3:2;
   if(count===4&&available/2<target*2&&tiles.clientWidth>=target*4+30)columns=4;
   const rows=Math.ceil(count/columns),height=Math.max(target,Math.min(170,Math.floor((available-10*(rows-1))/rows)));
   tiles.style.gridTemplateColumns=`repeat(${columns},minmax(0,1fr))`;tiles.style.setProperty('--quiz-tile-height',height+'px');
  }
  if(!quizObservers.has(quiz)){const ro=new ResizeObserver(()=>quizLayout(quiz));ro.observe(card);quizObservers.set(quiz,ro);}
 }

 function menuLayout(menu){
  if(menu.ictlLayout){menu.ictlLayout();return;}
  if(!coordinateMenus.has(menu))coordinateMenus.set(menu,[...menu.children].filter(e=>!e.matches('svg,.ret')).map(e=>{const c=getComputedStyle(e);return {e,x:parseFloat(c.left),y:parseFloat(c.top),h:e.matches('.leaf')?e.offsetHeight:null}}));
  const sx=menu.clientWidth/1014,sy=menu.clientHeight/507;
  for(const {e,x,y,h} of coordinateMenus.get(menu)){if(Number.isFinite(x))e.style.left=x*sx+'px';if(Number.isFinite(y))e.style.top=y*sy+'px';if(h!==null){e.style.height=h*sy+'px';e.style.width=Math.max(100,menu.clientWidth-x*sx-26)+'px';}}
  const svg=menu.querySelector('svg.rib');if(svg){svg.setAttribute('preserveAspectRatio','none');svg.setAttribute('width','100%');svg.setAttribute('height','100%');}
 }
 function update(){
  pending=false;frame.classList.remove('mobile-layout','short-layout','portrait-layout');
  const scene=[...view.children].find(e=>e.matches('.scene,.map,.result,.quiz'));
  if(scene?.querySelector(':scope > .panel'))scene.classList.add('fluid-activity');
  let surface=view.querySelector(':scope > .legacy-surface');
  if(scene&&!scene.matches(modern)){
   surface=document.createElement('div');surface.className='legacy-surface';
   const inner=document.createElement('div');inner.className='legacy-content';scene.before(surface);surface.append(inner);inner.append(scene);
  }
  if(surface){
   const inner=surface.firstElementChild,content=inner.firstElementChild;
   surface.style.background=getComputedStyle(content).background;
   const scale=Math.min(view.clientWidth/1014,view.clientHeight/507);
   const layout='width:1014px;height:507px;position:absolute;left:'+((view.clientWidth-1014*scale)/2)+'px;top:'+((view.clientHeight-507*scale)/2)+'px;transform-origin:0 0;transform:scale('+scale+')';
   if(inner.dataset.layout!==layout){inner.style.cssText=layout;inner.dataset.layout=layout;}
  }
  const menu=view.querySelector(':scope > .map');if(menu)menuLayout(menu);
  for(const [quiz,observer] of quizObservers)if(!quiz.isConnected){observer.disconnect();quizObservers.delete(quiz);}
  const quiz=view.querySelector(':scope > .quiz');if(quiz)quizLayout(quiz);
 }
 const schedule=()=>{if(!pending){pending=true;requestAnimationFrame(update)}};
 new MutationObserver(schedule).observe(view,{childList:true});
 new ResizeObserver(schedule).observe(view);addEventListener('resize',schedule);
 if(window.visualViewport){
  const visible=()=>{const v=window.visualViewport,inset=v.scale===1?Math.max(0,innerHeight-v.height-v.offsetTop):0;document.documentElement.style.setProperty('--keyboard-inset',inset+'px');schedule();};
  window.visualViewport.addEventListener('resize',visible);visible();
 }
 update();
})();
