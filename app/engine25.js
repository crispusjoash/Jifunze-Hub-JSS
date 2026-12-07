// engine25.js: one bottom strip. The yellow #banner is the only bar under a page: the page's player controls (play / replay / progress)
// are docked on its left and the page's instruction text (from its .fsn-bar, which is hidden) is shown on its right.
// Nothing floats over the page any more. setUI (engine.js) writes its own text into banner.dataset.text.
(function () {
  const b = document.getElementById('banner'), view = document.getElementById('view');
  b.innerHTML = '<div class="dock"></div><span class="bt"></span>'; const dock = b.querySelector('.dock'), bt = b.querySelector('.bt');
  const owners = new Map();
  const sync = () => {
    for (const [ctl, owner] of owners) if (!owner.isConnected) { ctl.remove(); owners.delete(ctl); }
    view.querySelectorAll('.vbar2').forEach((ctl) => { if (!ctl.querySelector('.vb-play')) return; const owner = ctl.closest('.scene') || ctl.closest('#view > *') || view.firstElementChild; if (!owner) return; dock.append(ctl); owners.set(ctl, owner); });
    const fb=view.querySelector('.fsn-bar'),hint=view.querySelector('.rv-hint'),own=b.dataset.text||'',txt=hint?hint.textContent.trim():own||(fb?fb.textContent.trim():'');
    if (bt.textContent !== txt) bt.textContent = txt;
    b.classList.toggle('has-board-player',!!dock.querySelector('.bd-ctrl'));
    b.classList.toggle('ready', !!own || !!(fb && fb.classList.contains('ready')));
    b.classList.toggle('on', !!txt || dock.children.length > 0);
  };
  new MutationObserver(() => sync()).observe(view, { childList: true, subtree: true, characterData: true, attributes: true, attributeFilter: ['class'] });
  setInterval(sync, 300); window.ictlStrip = sync;
})();
