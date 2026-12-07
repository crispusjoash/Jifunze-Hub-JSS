// Primary-style notepad layout, using the corrected JSS teaching content.
(function () {
  function visualFor(page,beat,index,authored){
    let visual=beat.visual||{};const step=authored?page.steps?.[index]:null;
    // Authored table/diagram data must survive the primary notepad layout.
    if(step?.teaching?.length)visual={kind:'teaching',structures:step.teaching};
    const node=document.createElement('div');node.innerHTML=step?.t||beat.html||'';
    const unit={title:node.querySelector('h3,h4')?.textContent||step?.h||beat.title||page.title,html:node.innerHTML};
    if(window.ictlAnatomy){
      if(visual.kind==='gallery'){
        const items=visual.items.filter(item=>ictlAnatomy.relevantToUnit(item.img,unit,page));visual=items.length?{...visual,items}:{kind:'none'};
      }else if(visual.kind==='teaching'){
        const structures=(visual.structures||[]).map(data=>ictlJssNotes.filterTeaching(data,page,unit.html,unit.title)).filter(Boolean).filter(data=>{const model=data.kind==='anatomy'?data:data.kind==='boardfig'?ictlAnatomy.fromOps(data.ops,data.caption):null;return !model||ictlAnatomy.relevantToUnit(model,unit,page)});visual=structures.length?{...visual,structures}:{kind:'none'};
      }
    }
    if(['concept','none'].includes(visual.kind)||visual.kind==='working'&&visual.delivery==='direct'&&!visual.diagram)return {kind:'none'};
    return visual;
  }
  window.ictlPrimaryNotesVisual=visualFor;
  const fallback = kinds.npad;
  kinds.npad = (page, view, api) => {
    const topic = ictlJssNotes.context(page).topic;
    const item = topic?.items?.find(item => item.pages?.includes(page));
    if (!ictlJssNotes.isJss() || !(item?.id === 'nc' || /notes cards/i.test(item?.title || ''))) return fallback(page, view, api);
    const authored=!page.work&&!page.story?.beats?.length;
    const story=ictlJssNotes.make(page,{wholeSteps:authored});
    if (!story.beats.length) return fallback(page, view, api);
    let previousKind,modelIndex=0;
    const authoredTeacher=(page.pics||[]).find(pic=>pic.img?.startsWith('char:'))?.img;
    const teacherName=authoredTeacher?.split(':')[1]||ictlJssNotes.context(page).mod?.hero||ictlJssNotes.context(page).subject?.avatar||'zuri';
    function guide(area,hasVisual,index){
      if(!authoredTeacher&&(hasVisual||page.work&&window.ictlAnswerDelivery?.mode(page)!=='direct'))return;
      const who=teacherName,pose=page.poses?.[index%page.poses.length]||authoredTeacher?.split(':')[2]||'point';
      const wrap=document.createElement('div');wrap.className='notes-teacher '+(hasVisual?'accent':'large');const img=new Image();img.className='person art';img.alt='Lesson guide';img.src=ART.char(who,pose);wrap.append(img);area.append(wrap);area.classList.toggle('with-teacher-accent',!!hasVisual);
    }
    const classic = {
      title:page.title,pics:[],
      steps: authored?page.steps.map(step=>({...step})):story.beats.map(beat => ({ t: (beat.title && beat.title !== page.title ? '<h4>'+esc(beat.title)+'</h4>' : '') + (beat.html || '<p>' + esc(beat.caption || '') + '</p>') })),
      onCardDraw(area, index) {
        const beat=story.beats[index];previousKind=undefined;area.replaceChildren();const content=document.createElement('div');content.className='primary-card-visual';area.append(content);
        let visual = visualFor(page,beat,index,authored);
        if (!['gallery','teaching'].includes(visual.kind) && page.learningModel && window.ictlLessonModels?.types.includes(page.learningModel.type)) {
          area.closest('.kit').classList.remove('primary-card-text-only');
          content.innerHTML=ictlLessonModels.svg(page.learningModel,{phase:4});guide(area,true,index);
          return;
        }
        if (!['gallery','teaching'].includes(visual.kind) && page.ptWalkthrough && window.ictlPtArt) {
          const plan=page.ptWalkthrough;
          const caption=ictlAnswerDelivery.plain(beat.html||beat.caption||'').toLocaleLowerCase();
          const selected=plan.nodes.findIndex(node=>[node.label,node.key].some(term=>term&&term.length>=3&&caption.includes(term.toLocaleLowerCase())));
          if(selected>=0)modelIndex=selected;
          area.closest('.kit').classList.remove('primary-card-text-only');
          content.innerHTML=ictlPtArt.draw(plan,{index:Math.min(modelIndex,plan.nodes.length-1),safe:false,power:true,removed:false,equipped:false,action:'',blocked:false,ramCleared:false,removedKey:null,protectedKeys:new Set(),desktop:{on:true,saved:false,text:''}},page,0);guide(area,true,index);
          return;
        }
        const hasVisual = visual.kind && visual.kind !== 'none';
        area.closest('.kit').classList.remove('primary-card-text-only');
        if (hasVisual) previousKind = ictlSilentRenderer.paint(content,visual,previousKind,page);
        else {previousKind=undefined;}
        guide(area,hasVisual,index);
      }
    };
    const result = ictlPrimaryCardRenderer(classic, view, api);
    view.lastElementChild?.classList.add('primary-style-notes');
    document.body.classList.remove('notes-focus');
    const pageText = direction => {
      ictlCardFit.scan(view); let moved=false;
      for(const pager of ictlCardFit.pagers(view))if(pager.node.getClientRects().length)moved=pager.move(direction)||moved;
      return moved;
    };
    return {...result,advance(){return pageText(1)||result.advance?.()||false},back(){return pageText(-1)||result.back?.()||false}};
  };
})();
