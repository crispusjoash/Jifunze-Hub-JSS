// Keep the tools menu out of the way during learning.
(function(){const tools=document.getElementById('lesson-tools');
 document.addEventListener('click',event=>{if(!tools.contains(event.target)||event.target.closest('#tools button'))tools.open=false;});
 document.addEventListener('keydown',event=>{if(event.key==='Escape'&&tools.open){tools.open=false;tools.querySelector('summary').focus();}});
})();
