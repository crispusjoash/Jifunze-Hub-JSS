// engine19.js: global look-and-feel changes requested by the user.
//  1. No cartoon scene backgrounds anywhere: every page sits on a clean white board (hotspot pages keep their picture because the picture IS the activity).
//  2. Cartoon characters are replaced by cut-out photographs of real people whose lower edge fades into the page (like Fusion's guide kids).
//  3. Topic title card: "By the end of this lesson, the learner should be able to:" followed by the outcome.
(function () {
  const baseStage = stage; stage = function (p) { if (p && (p.keepScene || p.type === 'hotspot' || /^ph-/.test(p.bg || ''))) return baseStage(p); if (p && /^bright-\d+$/.test(p.bg || '')) return baseStage(p);
    const s = el('div', 'scene board'); (p && p.props || []).filter((o) => o.img).forEach((o) => s.insertAdjacentHTML('beforeend', `<img class="propimg" src="${ART.prop(o.img)}" style="left:${o.x}px;bottom:${o.y}px;height:${o.h}px" draggable="false">`)); return s; };
  // cut-out photo guides were judged too young for Grade 9; the cartoon characters are used again (backgrounds stay plain)
  const GUIDE = {}; const basePerson = person;
  person = function (who, pose, h) { const g = GUIDE[who]; if (g) return `<img class="person cutg" src="${ART.cut(g)}" style="height:${Math.round((h || 230) * 1.15)}px" alt="" draggable="false">`; return basePerson(who, pose, h); };
  kinds.title = (p, v, api) => {
    const sc = stage({ bg: 'none' }); sc.classList.add('titlecard'); v.append(sc);
    const outcome = p.heading; const box = el('div', 'tbox', `<div class="tlabel">Topic ${p.n} of ${p.total}</div><div class="tsub">By the end of this lesson, the learner should be able to:</div><h1>${outcome}</h1>${p.kiq ? `<div class="tkiq"><b>Key inquiry ${p.kiq.length > 1 ? 'questions' : 'question'}</b><ul>${p.kiq.map((q) => `<li>${q}</li>`).join('')}</ul></div>` : ''}`);
    sc.append(box); const a = actor(sc, p.char || 'amani', 790, 'wave', 250); a.classList.add('talking');
    const groups = [{ el: box.querySelector('.tsub') }, { el: box.querySelector('h1') }, ...[...box.querySelectorAll('.tkiq li')].map((li) => ({ el: li }))];
    const pl = textPlayer(groups, { speed: 1.1, onDone: () => a.classList.remove('talking') });
    return { advance: () => { if (!pl.finished) { pl.skip(); return true; } return false; } };
  };

  // ---- Back button: goes up one level (lesson -> module map -> strand -> course menu), shown whenever there is somewhere to go back to
  const back = document.getElementById('back2'); const view = document.getElementById('view');
  const refresh = () => { if (back) back.hidden = !(ctx.mod || ctx.strand || window.__chessExit); };
  window.ictl.back = () => { if (window.__chessExit) return window.__chessExit(); if (view.querySelector('.map') && ctx.topic) { ctx.topic = null; return moduleMap(ctx.mod); } if (view.querySelector('.map') && ctx.group) { ctx.group = null; return moduleMap(ctx.mod); } if (view.querySelector('.map') && ctx.strand) return strandMenu(ctx.strand); if (ctx.mod && !view.querySelector('.map')) return moduleMap(ctx.mod); return courseMenu(); };
  if (back) { back.onclick = () => { sfx.play('click'); window.ictl.back(); }; new MutationObserver(refresh).observe(view, { childList: true }); refresh(); }

  // ---- explore pages can use a cut-out picture: img:{kind:'cut', key:'pliers'}
  const exploreBase = kinds.explore; kinds.explore = (p, v, api) => { const I = p.img || {}; if (I.kind === 'cut') p = { ...p, img: { html: `<img class="xcut" src="${ART.cut(I.key)}" alt="" draggable="false">` } }; return exploreBase(p, v, api); };
})();
