// Chess (main menus -> Chess). The game page is app/chess/index.html: rules by chess.js (BSD-2), computer by a bounded js-chess-engine (MIT) worker, pieces by Chessnut (Apache-2.0); see app/vendor/LICENSES.md
(function () {
  const { ctx } = window.ictl;
  const view = document.getElementById('view');
  function openChess() {
    navigationEpoch++;
    if (window.sfx) try { sfx.play('click'); } catch (e) {}
    view.innerHTML = ''; document.getElementById('overlay').hidden = true; ctx.mod = null; ctx.strand = null;
    const strip = document.getElementById('strip'); strip.textContent = 'Chess';
    const fr = document.createElement('iframe'); fr.src = 'chess/index.html'; fr.title = 'Chess';fr.allowFullscreen=true; fr.id = 'chess-frame';
    fr.style.cssText = 'position:absolute;inset:0;width:100%;height:100%;border:0;background:#f3ecfb'; view.style.removeProperty('position'); view.append(fr);
    const on = (e) => { if (!fr.isConnected) { window.removeEventListener('message', on); return; } if (e.source === fr.contentWindow && e.data && e.data.type === 'chess-exit') { leaveChess(); } };
    window.addEventListener('message', on);
    const leaveChess = () => { window.__chessExit = null; window.removeEventListener('message', on); (ctx.subject && ctx.grade && window.__chessFrom === 'subjects' ? window.ictl.subjectMenu : window.ictl.gradeMenu)(); };
    window.__chessExit=()=>fr.contentWindow.postMessage({type:'chess-request-exit'},location.origin==='null'?'*':location.origin);   // the big X and the top-left Back arrow leave chess too
    const back = document.getElementById('back2'); if (back) back.hidden = false;
    const gone = new MutationObserver(() => { if (!fr.isConnected) { window.__chessExit = null; window.removeEventListener('message', on); gone.disconnect(); } }); gone.observe(view, { childList: true });
  }
  window.openChess = openChess; window.ictl.openChess = openChess;
})();
