// Shared parent navigation for desktop, touch and Android system Back.
(function(){
 const view=document.getElementById('view'),button=document.getElementById('back2');
 function root(){return !!document.getElementById('cover')||!!view.querySelector('.grade-menu');}
 function back(){
  const dialog=document.querySelector('dialog[open]');if(dialog){dialog.close();return true;}
  const overlay=document.getElementById('overlay');if(!overlay.hidden){overlay.hidden=true;return true;}
  const panel=view.querySelector('.tw-notes,.ml-notes,.pt-notes-panel');
  if(panel){const close=panel.querySelector('header button');if(close){close.click();return true;}}
  const tools=document.getElementById('lesson-tools');if(tools?.open){tools.open=false;return true;}
  navigationEpoch++;
  if(window.__chessExit){window.__chessExit();return true;}
  if(root())return false;
  const strip=document.getElementById('strip').textContent;
  if(strip==='Subjects'){ictl.gradeMenu();return true;}
  if(strip==='Religious Education'){ictl.subjectMenu();return true;}
  if(ctx.mod){
   if(view.querySelector('.map')){
    if(ctx.topic){ctx.topic=null;moduleMap(ctx.mod);}
    else if(ctx.group){ctx.group=null;moduleMap(ctx.mod);}
    else if(ctx.strand){strandMenu(ctx.strand);}
    else courseMenu();
   }else moduleMap(ctx.mod);
   return true;
  }
  if(ctx.strand){courseMenu();return true;}
  ictl.subjectMenu();return true;
 }
 window.ictlNavigateBack=back;window.ictl.back=back;
 button.onclick=()=>{sfx.play('click');back();};
 const refresh=()=>{
  const panel=document.querySelector('dialog[open]')||!document.getElementById('overlay').hidden||document.getElementById('lesson-tools')?.open||view.querySelector('.tw-notes,.ml-notes,.pt-notes-panel');
  const hidden=root()&&!panel;if(button.hidden!==hidden)button.hidden=hidden;
 };
 new MutationObserver(refresh).observe(document.body,{childList:true,subtree:true,attributes:true,attributeFilter:['hidden','open']});refresh();
})();
