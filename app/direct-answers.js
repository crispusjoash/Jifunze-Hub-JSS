// Direct responses bypass the generic checklist, while authored manipulable
// models retain their renderer and use the same question/answer units.
(function(){
 const base=kinds.npad;
 kinds.npad=(page,view,api)=>{
  if(ictlJssNotes.isJss()&&ictlAnswerDelivery.mode(page)==='direct'&&!page.learningModel&&!page.ptWalkthrough)
   return ictlSilentRenderer.render(page,view,ictlJssNotes.make(page));
  return base(page,view,api);
 };
})();
