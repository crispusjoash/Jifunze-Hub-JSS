// Offline game settings, appearance and records. State changes are owned by
// chess-game.js so cancelling a dialog cannot change the active game.
(function(){
 'use strict';
 const $=s=>document.querySelector(s),escape=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
 const names={walnut:'Wood',marble:'Marble',porcelain:'Porcelain',wood:'Wood',glass:'Glass',flat:'Flat'};
 const checks=[['animations','Display animations'],['sound','Play sounds'],['tips','Show tips'],['autoContinue','Always continue saved game'],['autoSave','Always save game on exit'],['lastMove','Show last move'],['legal','Show valid moves'],['flip','Rotate board when playing head to head'],['topDown','Top down view'],['returnCamera','Rotate board back after free view'],['coordinates','Show board coordinates']];
 const graphics=[['view3d','Show 3D view'],['detail','High detail pieces'],['reflections','Show reflections'],['gloss','High gloss shine'],['smooth','Smooth edges']];
 const presets={low:{detail:false,reflections:false,gloss:false,smooth:false},balanced:{detail:false,reflections:true,gloss:false,smooth:true},high:{detail:true,reflections:true,gloss:true,smooth:true}};
 const checkbox=([key,label])=>'<label class="check-setting"><input type="checkbox" id="option-'+key+'"><span>'+label+'</span></label>';
 function create(api){
  function options(){
   const value=api.values(),p=value.prefs,c=value.config;
   api.show('<h1>Options</h1><div class="native-options"><fieldset><legend>Players and difficulty</legend><label>Play against <select id="option-mode"><option value="cpu">Computer</option><option value="two">A friend on this device</option></select></label><label>Play as <select id="option-colour"><option value="w">White</option><option value="b">Black</option><option value="r">Random colour</option></select></label><label>Difficulty <select id="option-level">'+Array.from({length:10},(_,i)=>'<option value="'+(i+1)+'">Level '+(i+1)+'</option>').join('')+'</select></label></fieldset><fieldset><legend>Game behaviour</legend>'+checks.map(checkbox).join('')+'</fieldset><fieldset><legend>Graphics quality</legend><label>Preset <select id="option-quality"><option value="high">High</option><option value="balanced">Balanced</option><option value="low">Low</option><option value="custom">Custom</option></select></label>'+graphics.map(checkbox).join('')+'<p class="setting-note">High detail uses the original detailed models. Your game is preserved when graphics settings change.</p></fieldset></div><div class="dialog-actions"><button class="btn" id="options-save">Apply</button><button class="btn alt" id="options-cancel">Cancel</button></div>');
   $('#option-mode').value=c.mode;$('#option-colour').value=c.colour;$('#option-level').value=c.level;$('#option-quality').value=p.quality;
   for(const[key]of checks)$('#option-'+key).checked=key==='sound'?value.sound:key==='flip'?c.flip:!!p[key];
   for(const[key]of graphics)$('#option-'+key).checked=key==='detail'?p.detail!=='low':key==='view3d'?value.view3d:!!p[key];
   $('#option-quality').onchange=()=>{const preset=presets[$('#option-quality').value];if(preset)for(const[key,v]of Object.entries(preset))$('#option-'+key).checked=v;};
   for(const[key]of graphics)if(key!=='view3d')$('#option-'+key).onchange=()=>$('#option-quality').value='custom';
   $('#options-cancel').onclick=api.close;
   $('#options-save').onclick=()=>{
    const next={prefs:{...p},config:{...c},sound:$('#option-sound').checked,view3d:$('#option-view3d').checked};
    for(const[key]of checks)if(!['sound','flip'].includes(key))next.prefs[key]=$('#option-'+key).checked;
    for(const[key]of graphics)if(!['detail','view3d'].includes(key))next.prefs[key]=$('#option-'+key).checked;
    next.prefs.detail=$('#option-detail').checked?'high':'low';next.prefs.quality=$('#option-quality').value;
    next.config.mode=$('#option-mode').value;next.config.colour=$('#option-colour').value;next.config.level=Number($('#option-level').value);next.config.flip=$('#option-flip').checked;
    api.applySettings(next);
   };
  }
  function appearance(){
   const p=api.values().prefs;
   api.show('<h1>Change Appearance</h1><p>Choose the board and pieces. Your current game will continue.</p><div class="appearance-choices"><fieldset><legend>Chessboard</legend><label>Board <select id="appearance-board">'+['walnut','marble','porcelain'].map(v=>'<option value="'+v+'">'+names[v]+'</option>').join('')+'</select></label><div class="appearance-thumbs">'+['walnut','marble','porcelain'].map(v=>'<button type="button" class="appearance-thumb" data-board="'+v+'"><img src="titans-ui/board-'+(v==='walnut'?'wood':v)+'.png" alt=""><span>'+names[v]+'</span></button>').join('')+'</div></fieldset><fieldset><legend>Chess pieces</legend><label>Pieces <select id="appearance-pieces">'+['wood','porcelain','glass','flat'].map(v=>'<option value="'+v+'">'+names[v]+'</option>').join('')+'</select></label><div class="appearance-thumbs">'+['wood','porcelain','glass','flat'].map(v=>'<button type="button" class="appearance-thumb" data-pieces="'+v+'"><img src="titans-ui/pieces-'+v+'.png" alt=""><span>'+names[v]+'</span></button>').join('')+'</div></fieldset></div><label class="check-setting"><input type="checkbox" id="appearance-random"><span>Randomly choose the board and pieces for each new game</span></label><div class="dialog-actions"><button class="btn" id="appearance-save">Apply appearance</button><button class="btn alt" id="appearance-cancel">Cancel</button></div>');
   $('#appearance-board').value=p.theme;$('#appearance-pieces').value=p.pieces;$('#appearance-random').checked=p.randomAppearance;
   const mark=()=>document.querySelectorAll('.appearance-thumb').forEach(b=>{const on=b.dataset.board?b.dataset.board===$('#appearance-board').value:b.dataset.pieces===$('#appearance-pieces').value;b.classList.toggle('selected',on);b.setAttribute('aria-pressed',String(on));});
   for(const b of document.querySelectorAll('.appearance-thumb'))b.onclick=()=>{if(b.dataset.board)$('#appearance-board').value=b.dataset.board;else $('#appearance-pieces').value=b.dataset.pieces;mark();};
   $('#appearance-board').onchange=$('#appearance-pieces').onchange=mark;mark();
   $('#appearance-cancel').onclick=api.close;$('#appearance-save').onclick=()=>api.appearance({theme:$('#appearance-board').value,pieces:$('#appearance-pieces').value,randomAppearance:$('#appearance-random').checked});
  }
  function statistics(){
   const rows=api.statistics();
   api.show('<h1>Chess Statistics</h1><p>Games against the computer, stored on this device.</p><label class="statistics-level">Statistics for <select id="statistics-level">'+Array.from({length:10},(_,i)=>'<option value="'+(i+1)+'">Level '+(i+1)+'</option>').join('')+'</select></label><dl id="statistics-detail" class="statistics-detail"></dl><details><summary>All difficulty levels</summary><table class="stat-table"><thead><tr><th>Level</th><th>Won</th><th>Lost</th><th>Drawn</th></tr></thead><tbody>'+Object.entries(rows).map(([level,r])=>'<tr><td>'+level+'</td><td>'+r.wins+'</td><td>'+r.losses+'</td><td>'+r.draws+'</td></tr>').join('')+'</tbody></table></details><div class="dialog-actions"><button class="btn" id="statistics-close">Close</button><button class="btn alt" id="statistics-clear">Reset statistics</button></div>');
   $('#statistics-level').value=api.values().config.level;
   const draw=()=>{const r=rows[$('#statistics-level').value],total=r.wins+r.losses+r.draws,percent=n=>total?(n*100/total).toFixed(1)+'%':'0%';const facts=[['Games played',total],['Games won',r.wins],['Win percentage',percent(r.wins)],['Games drawn',r.draws],['Draw percentage',percent(r.draws)],['Longest winning streak',r.longestWins],['Longest drawing streak',r.longestDraws],['Longest losing streak',r.longestLosses],['Current streak',r.currentCount?(r.currentKind==='wins'?'Won':r.currentKind==='draws'?'Drawn':'Lost')+' '+r.currentCount:'None']];$('#statistics-detail').innerHTML=facts.map(([k,v])=>'<dt>'+k+'</dt><dd>'+escape(v)+'</dd>').join('');};
   $('#statistics-level').onchange=draw;draw();$('#statistics-close').onclick=api.close;$('#statistics-clear').onclick=()=>api.confirm('Reset statistics?','This resets the chess record on this device.','Reset',()=>{api.clearStatistics();statistics();});
  }
  function changedSettings(){api.show('<h1>Changed Game Settings</h1><p>The new opponent, colour or difficulty will apply to your next game.</p><p>You can finish the current game, or start a new one now. Starting again counts as a loss for an unfinished computer game.</p><div class="dialog-actions"><button class="btn" id="settings-new-game">Start a new game</button><button class="btn alt" id="settings-finish-game">Finish this game</button></div>');$('#settings-new-game').onclick=api.newGame;$('#settings-finish-game').onclick=api.close;}
  function exit(){api.show('<h1>Exit Game</h1><p>What do you want to do with your game in progress?</p><div class="dialog-actions"><button class="btn" id="exit-save">Save and exit</button><button class="btn alt" id="exit-discard">Exit without saving</button><button class="btn alt" id="exit-cancel">Keep playing</button></div>');$('#exit-save').onclick=()=>api.exit(true);$('#exit-discard').onclick=()=>api.confirm('Exit without saving?','This removes the unfinished game and counts as a loss against the computer.','Exit without saving',()=>api.exit(false));$('#exit-cancel').onclick=api.close;}
  function saved(){api.show('<h1>Saved Game Found</h1><p>Continue your saved game where you left off, or start a new game.</p><label class="check-setting"><input id="resume-always" type="checkbox"><span>Always continue saved game</span></label><div class="dialog-actions"><button class="btn" id="resume-saved-game">Continue saved game</button><button class="btn alt" id="resume-new-game">New game</button></div>');$('#resume-saved-game').onclick=()=>{api.autoContinue($('#resume-always').checked);api.resume();};$('#resume-new-game').onclick=api.newGame;}
  return {options,appearance,statistics,changedSettings,exit,saved};
 }
 window.ChessDialogs={create};
})();
