(function () {
  'use strict';
  const $ = (s) => document.querySelector(s);

  // ---------- original local PCM effects, with synthesised fallback
  const SND = (function () {
    let ac = null, on = true;
    try { on = localStorage.getItem('chess-sound') !== 'off'; } catch (e) {}
    function ctx() { if (!ac) { try { ac = new (window.AudioContext || window.webkitAudioContext)(); } catch (e) { return null; } } if (ac.state === 'suspended') ac.resume().catch(()=>{}); return ac; }
    function tone(f, t0, dur, type, vol, f2) {
      const a = ctx(); if (!a) return; const o = a.createOscillator(), g2 = a.createGain(), t = a.currentTime + t0;
      o.type = type || 'sine'; o.frequency.setValueAtTime(f, t); if (f2) o.frequency.exponentialRampToValueAtTime(f2, t + dur);
      g2.gain.setValueAtTime(0.0001, t); g2.gain.exponentialRampToValueAtTime(vol, t + 0.006); g2.gain.exponentialRampToValueAtTime(0.0001, t + dur);
      o.connect(g2); g2.connect(a.destination); o.start(t); o.stop(t + dur + 0.02);
    }
    function knock(t0, vol, f) { tone(f || 190, t0, 0.09, 'triangle', vol, (f || 190) * 0.55); tone((f || 190) * 3.1, t0, 0.04, 'square', vol * 0.25); }
    const fx = {
      move() { knock(0, 0.5); }, capture() { knock(0, 0.7, 150); knock(0.07, 0.5, 120); },
      castle() { knock(0, 0.45); knock(0.14, 0.5, 170); }, check() { knock(0, 0.5); tone(880, 0.1, 0.16, 'sine', 0.22); tone(1175, 0.2, 0.2, 'sine', 0.2); },
      promote() { [523, 659, 784, 1047].forEach((f, i) => tone(f, i * 0.08, 0.18, 'triangle', 0.25)); },
      win() { [523, 659, 784, 1047].forEach((f, i) => tone(f, i * 0.12, 0.3, 'triangle', 0.3)); tone(1047, 0.5, 0.6, 'sine', 0.25); },
      lose() { [392, 330, 262].forEach((f, i) => tone(f, i * 0.2, 0.35, 'sine', 0.3)); },
      draw() { tone(440, 0, 0.3, 'sine', 0.25); tone(440, 0.25, 0.4, 'sine', 0.2); }, start() { knock(0, 0.35); knock(0.12, 0.35, 230); },
      illegal() { tone(140, 0, 0.14, 'sawtooth', 0.15); }
    };
    const decoded=new Map();let soundEpoch=0;
    const nativeFiles={capture:'chess_piecetaken',check:'check',win:'checkmatewin',lose:'checkmatelose',illegal:'illegalmove'};
    function original(name){
      const a=ctx();if(!a)return Promise.reject(new Error('Audio unavailable'));
      if(!decoded.has(name))decoded.set(name,fetch('titans-ui/'+name+'.wav').then(r=>{if(!r.ok)throw new Error('Missing sound');return r.arrayBuffer()}).then(b=>a.decodeAudioData(b)).catch(e=>{decoded.delete(name);throw e}));
      return decoded.get(name);
    }
    function play(n){if(!on)return;const epoch=soundEpoch,name=n==='move'||n==='castle'?'movepiece'+(1+Math.floor(Math.random()*6)):nativeFiles[n];
      if(!name){try{fx[n]?.()}catch(_){}return;}
      original(name).then(buffer=>{if(!on||epoch!==soundEpoch)return;const a=ctx();if(!a)return;const source=a.createBufferSource();source.buffer=buffer;source.connect(a.destination);source.start();if(n==='castle'){const rook=a.createBufferSource();rook.buffer=buffer;rook.connect(a.destination);rook.start(a.currentTime+.14);}}).catch(()=>{if(on&&epoch===soundEpoch)try{fx[n]?.()}catch(_){}});
    }
    return { play, get on() { return on; },set(value){soundEpoch++;on=!!value;try{localStorage.setItem('chess-sound',on?'on':'off')}catch(_){}return on;}, toggle() { this.set(!on);if(on)play('move');return on; } };
  })();
  const LEVELS=Object.fromEntries(Array.from({length:10},(_,i)=>[i+1,{name:i<2?'Beginner':i<4?'Casual':i<7?'Intermediate':'Challenging'}]));
  const PVAL = { p: 1, n: 3, b: 3, r: 5, q: 9, k: 0 }, NAME = { w: 'White', b: 'Black' };
  const img = (c, t) => {if(prefs.pieces==='flat'||view3d){const index=['p','n','b','r','q','k'].indexOf(t)+(c==='b'?6:0);return `<span class="native-flat-piece" aria-hidden="true" style="background-position:${index%4*100/3}% ${Math.floor(index/4)*100/3}%"></span>`;}return `<img src="../vendor/chess/pieces/${c}${t.toUpperCase()}.svg" alt="">`;};
  const cfg = { mode: 'cpu', level: 3, colour: 'w', flip: true };
  const prefs={theme:'walnut',pieces:'wood',legal:true,coordinates:true,animations:!matchMedia('(prefers-reduced-motion: reduce)').matches,lastMove:true,tips:true,autoContinue:false,autoSave:false,returnCamera:true,reflections:true,gloss:true,smooth:true,detail:'high',quality:'high',topDown:false,randomAppearance:false,controls:false};
  const read=(key,fallback)=>{try{return JSON.parse(localStorage.getItem(key))??fallback}catch(_){return fallback}};
  const write=(key,value)=>{try{localStorage.setItem(key,JSON.stringify(value));return true}catch(_){return false}};
  const stored=read('jifunze.chess.settings',{});for(const key of Object.keys(prefs))if(typeof prefs[key]==='boolean'&&typeof stored[key]==='boolean')prefs[key]=stored[key];if(['walnut','marble','porcelain'].includes(stored.theme))prefs.theme=stored.theme;if(['wood','porcelain','glass','flat'].includes(stored.pieces))prefs.pieces=stored.pieces;else if(stored.pieces==='ivory')prefs.pieces='porcelain';else if(stored.pieces==='silver')prefs.pieces='glass';if(['high','low'].includes(stored.detail))prefs.detail=stored.detail;if(['low','balanced','high','custom'].includes(stored.quality))prefs.quality=stored.quality;if(Number.isInteger(stored.level)&&stored.level>=1&&stored.level<=10)cfg.level=stored.level;if(['w','b','r'].includes(stored.colour))cfg.colour=stored.colour;if(typeof stored.flip==='boolean')cfg.flip=stored.flip;if(['cpu','two'].includes(stored.mode))cfg.mode=stored.mode;
  let nextConfig=null,resultConfig=null,discardOnExit=false;
  const pending=stored.pendingConfig;if(pending&&['cpu','two'].includes(pending.mode)&&Number.isInteger(pending.level)&&LEVELS[pending.level]&&['w','b','r'].includes(pending.colour)&&typeof pending.flip==='boolean')nextConfig={...pending};
  let hintMove=null,pendingCandidate=null,workerReady=false,pendingTimeout=null,engineTimer=null,gameId=0,recordedResult=null,savedResult=null;
  function settings(){write('jifunze.chess.settings',{...prefs,...cfg,pendingConfig:nextConfig});}

  let view3d = false, r3 = null, r3Loading = false, g, human = 'w', cpu = null, flipped = false, sel = null, targets = [], last = null, over = false, worker = null, jobId = 0, thinking = false, draws = 0;

  // ---------- 3D / Simple view (same game state, another renderer; falls back to Simple if WebGL is missing or slow)
  const store = { get() { try { return localStorage.getItem('chess.view'); } catch (e) { return null; } }, set(v) { try { localStorage.setItem('chess.view', v); } catch (e) {} } };
  let want3d = store.get() !== 'flat';
  function syncViewUI() { document.querySelectorAll('.vw').forEach((b) => b.classList.toggle('alt', (b.dataset.v === '3d') !== want3d)); $('#viewbtn').textContent = view3d ? '2D board' : '3D board';$('#reset-camera').disabled=$('#top-camera').disabled=!view3d; $('#game').classList.toggle('v3', view3d);$('#game').classList.toggle('controls-open',prefs.controls);$('#menu-controls').disabled=!view3d;$('#menu-controls').textContent=prefs.controls?'Hide controls':'Show controls'; }
  function release3D() {
    const previous = r3; r3 = null; view3d = false;
    previous?.destroy();
  }
  function create3D() {
    r3Loading = false;
    try {
      let next;
      next = window.Chess3D.create($('#board3d'), {
        artQuality:prefs.detail,antialias:prefs.smooth,
        onSquare: (n) => click(n),
        onSlow: () => {if(r3===next)$('#save-status').textContent='For smoother play, choose Balanced graphics in Game → Options.';},
        onUnavailable: () => {
          if (r3 !== next) return;
          release3D(); want3d = false; syncViewUI(); if (g) render();
        }
      });
      r3 = next;
    } catch (e) {
      r3 = null; $('#board3d').replaceChildren();
      console.warn('3D chess unavailable:',e.message); window.__chess3dError=e.message;
    }
    if (r3 && want3d) { view3d = true; r3.setAppearance?.(prefs);if(prefs.topDown)r3.topView(); }
    else { view3d = false; want3d = false; }
    syncViewUI(); if (g) render();
  }
  function setView(v3, remember) {
    want3d = v3; if (remember !== false) store.set(v3 ? '3d' : 'flat');
    if (!v3) { view3d = false; syncViewUI(); if (g) render(); return; }
    if (r3?.available === false) release3D();
    if (r3) { view3d = true; r3.setAppearance?.(prefs);syncViewUI(); if (g) render(); return; }
    // The renderer code stays loaded; only its lost GPU resources need rebuilding.
    if (window.Chess3D?.create) { create3D(); return; }
    if (r3Loading) return; r3Loading = true;
    const sc = document.createElement('script'); sc.src = 'chess3d.js?v=3';
    sc.onload = create3D;
    sc.onerror = () => { r3Loading = false; view3d = false; want3d = false; syncViewUI(); };
    document.head.append(sc);
  }
  document.querySelectorAll('.vw').forEach((b) => b.onclick = () => { want3d = b.dataset.v === '3d'; store.set(b.dataset.v); syncViewUI(); });
  $('#viewbtn').onclick = () => setView(!view3d);
  $('#turn').onclick = () => { flipped = !flipped; render();saveGame(); };
  $('#reset-camera').onclick=()=>{prefs.topDown=false;r3?.resetView();settings()};$('#top-camera').onclick=()=>{prefs.topDown=true;r3?.topView();settings()};

  // ---------- menu
  function pick(sel, v) { document.querySelectorAll(sel).forEach((b) => { const on = b.dataset.v === v; b.classList.toggle('alt', !on); }); }
  function levelUI(){const level=$('#difficulty');level.value=cfg.level;$('#difficulty-name').textContent=cfg.level+' · '+LEVELS[cfg.level].name;}$('#difficulty').oninput=e=>{cfg.level=Number(e.target.value);levelUI();settings();};
  document.querySelectorAll('.col').forEach((b) => b.onclick = () => { cfg.colour = b.dataset.v; pick('.col', b.dataset.v);settings(); });
  $('#flip').onclick = () => { cfg.flip = !cfg.flip; $('#flip').textContent = 'Turn the board each move: ' + (cfg.flip ? 'On' : 'Off'); $('#flip').classList.toggle('on', cfg.flip);settings();modeUI(); };
  document.querySelectorAll('#modeseg button').forEach((b) => b.onclick = () => { cfg.mode = b.dataset.m; modeUI(); });
  function modeUI() { $('#flip').textContent='Turn the board each move: '+(cfg.flip?'On':'Off');$('#flip').classList.toggle('on',cfg.flip);document.querySelectorAll('#modeseg button').forEach((b) => b.classList.toggle('on', b.dataset.m === cfg.mode)); $('#o-cpu').style.display = cfg.mode === 'cpu' ? '' : 'none'; $('#o-two').style.display = cfg.mode === 'two' ? '' : 'none'; }
  const sndLabel = () => { $('#snd').innerHTML = SND.on ? '&#128266; Sound' : '&#128263; Muted'; }; sndLabel(); $('#snd').onclick = () => { SND.toggle(); sndLabel(); };
  $('#start').onclick = () => { SND.play('start'); newGame(); }; $('#new').onclick = () => confirmBox('Start a new game?', 'The current game will be lost.', 'New game', () => newGame());
  $('#exit').onclick = requestExit;
  function showMenu() { saveGame();stopThinking();closeOv();levelUI();pick('.col',cfg.colour);modeUI();syncViewUI();updateResume(); $('#game').classList.remove('show'); $('#menu').style.display = 'flex'; }

  // ---------- engine worker
  function getWorker() {
    if(worker)return worker;
    workerReady=false;worker=new Worker('opponent-worker.js?v=2');
    const answer=d=>{if(d.id!==jobId||!thinking)return;if(d.provisional){pendingCandidate=d.move;return}clearTimeout(engineTimer);thinking=false;const legal=g.moves({verbose:true}),candidate=d.move||pendingCandidate,m=candidate&&legal.find(m=>m.from===candidate.from&&m.to===candidate.to&&(!m.promotion||m.promotion===(candidate.promotion||'q')));
      if(d.kind==='hint'){refresh();if(m){hintMove={from:m.from,to:m.to};sel=m.from;targets=g.moves({square:sel,verbose:true});render();$('#stxt').textContent='Hint: '+m.from+' → '+m.to;}return;}
      const fallback=legal.filter(m=>!m.promotion||m.promotion==='q').sort((a,b)=>(PVAL[b.captured]||0)-(PVAL[a.captured]||0))[0],move=m||fallback;if(move)doMove(move.from,move.to,move.promotion);else checkEnd();
    };
    worker.onmessage=e=>{if(e.currentTarget!==worker)return;if(e.data.ready){workerReady=true;if(thinking&&pendingTimeout){clearTimeout(engineTimer);engineTimer=setTimeout(pendingTimeout,4500)}return}answer(e.data)};worker.onerror=e=>{if(e.currentTarget!==worker)return;worker?.terminate();worker=null;workerReady=false;answer({id:jobId,kind:pendingKind,error:true})};return worker;
  }
  let pendingKind='move';
  function stopThinking(){const active=thinking;thinking=false;jobId++;clearTimeout(engineTimer);pendingTimeout=null;if(worker&&active){worker.terminate();worker=null;workerReady=false}}
  function requestMove(kind){pendingCandidate=null;thinking=true;pendingKind=kind;const id=++jobId;refresh();const fen=g.fen(),level=kind==='hint'?Math.max(6,cfg.level):cfg.level;setTimeout(()=>{if(!thinking||id!==jobId)return;let w;try{w=getWorker()}catch(_){thinking=false;refresh();$('#stxt').textContent='Computer play could not start. Choose Play a friend on the chess home screen.';return}pendingTimeout=()=>{if(!thinking||id!==jobId)return;w.terminate();worker=null;thinking=false;const legal=g.moves({verbose:true}),m=legal.find(m=>pendingCandidate&&m.from===pendingCandidate.from&&m.to===pendingCandidate.to&&(!m.promotion||m.promotion==='q'))||legal.find(m=>!m.promotion||m.promotion==='q');if(kind==='hint'){refresh();if(m){hintMove={from:m.from,to:m.to};sel=m.from;targets=g.moves({square:sel,verbose:true});render();$('#stxt').textContent='Hint: '+m.from+' → '+m.to;}return}if(m)doMove(m.from,m.to,m.promotion)};engineTimer=setTimeout(pendingTimeout,workerReady?4500:20000);w.postMessage({id,fen,level,kind})},kind==='hint'?0:220);}
  function askComputer(){if(over||cfg.mode!=='cpu'||g.turn()===human)return;requestMove('move');}
  $('#hint').onclick=()=>{if(canMove())requestMove('hint');};

  // ---------- game
  function newGame() {
    if(g&&!over&&g.history().length)recordResult(human==='w'?'b':'w');
    if(nextConfig){Object.assign(cfg,nextConfig);nextConfig=null;}
    resultConfig={...cfg};discardOnExit=false;settings();
    if(prefs.randomAppearance){prefs.theme=['walnut','marble','porcelain'][Math.floor(Math.random()*3)];prefs.pieces=['wood','porcelain','glass','flat'][Math.floor(Math.random()*4)];applyAppearance();}
    stopThinking();gameId++;recordedResult=null;hintMove=null;savedResult=null; g = new Chess(); sel = null; targets = []; last = null; over = false; draws = 0; closeOv();
    human = cfg.colour === 'r' ? (Math.random() < 0.5 ? 'w' : 'b') : cfg.colour;
    flipped = cfg.mode === 'cpu' ? human === 'b' : false;
    $('#menu').style.display = 'none'; $('#game').classList.add('show'); $('#draw').disabled = false; $('#resign').disabled = false;
    fit(); setView(want3d, false); if (!want3d) syncViewUI(); refresh();saveGame();askComputer();
  }
  function fit() {
    const g = $('#game'), narrow = matchMedia('(max-width:700px), (max-aspect-ratio:1/1)').matches;
    const W = innerWidth, H = innerHeight;
    const s = narrow ? Math.min((W - 45) / 8, (H - 160) / 8) : Math.min((H - 130) / 8, (W - 320) / 8);
    document.documentElement.style.setProperty('--sq', Math.max(28, Math.floor(s)) + 'px');
  }
  addEventListener('resize', fit);

  function render() {
    if (view3d && r3) {
      const pcs = []; for (const row of g.board()) for (const p of row) if (p) pcs.push({ sq: p.square, type: p.type, color: p.color });
      const captures=g.history({verbose:true}).flatMap((m,i)=>m.captured?[{id:i+':'+m.color,type:m.captured,color:m.color==='w'?'b':'w'}]:[]);
      r3.update({ gameId,captures,hint:hintMove, pieces: pcs, sel, targets: (prefs.legal?targets:[]).map((m) => ({ to: m.to, cap: !!g.get(m.to) || m.flags.includes('e') })), last:prefs.lastMove?last:null, check: g.inCheck() ? kingSq(g.turn()) : null, flipped });
      return;
    }
    renderFlat();
  }
  function renderFlat() {
    const b = $('#board'),focused=document.activeElement?.dataset.sq;b.innerHTML = '';b.setAttribute('role','grid');b.setAttribute('aria-label','Chess board');
    const checkSq = g.inCheck() ? kingSq(g.turn()) : null;
    for (let r = 0; r < 8; r++) for (let f = 0; f < 8; f++) {
      const file = flipped ? 7 - f : f, rank = flipped ? r : 7 - r, name = 'abcdefgh'[file] + (rank + 1);
      const d = document.createElement('div'); d.className = 'sq ' + ((file + rank) % 2 ? 'l' : 'd'); d.dataset.sq = name;
      d.style.left = f * 12.5 + '%'; d.style.top = r * 12.5 + '%';
      if (prefs.lastMove&&last && (name === last.from || name === last.to)) d.classList.add('last');
      if (name === sel) d.classList.add('sel');
      if (name === checkSq) d.classList.add('chk');
      const t = targets.find((m) => m.to === name); if (t&&prefs.legal) d.classList.add(g.get(name) || t.flags.includes('e') ? 'cap' : 'mv');
      if (f === 0&&prefs.coordinates) d.insertAdjacentHTML('beforeend', `<span class="co r">${rank + 1}</span>`); if (r === 7&&prefs.coordinates) d.insertAdjacentHTML('beforeend', `<span class="co f">${'abcdefgh'[file]}</span>`);
      const p = g.get(name); if (p) d.insertAdjacentHTML('beforeend', img(p.color, p.type));
      if(hintMove?.to===name)d.classList.add('hinted');d.setAttribute('role','gridcell');d.tabIndex=name===(focused||sel||'e2')?0:-1;d.setAttribute('aria-label',name+(p?' '+NAME[p.color]+' '+({p:'pawn',n:'knight',b:'bishop',r:'rook',q:'queen',k:'king'}[p.type]):' empty'));d.setAttribute('aria-selected',String(sel===name));d.onclick=()=>click(name);d.onkeydown=e=>{const delta={ArrowLeft:-1,ArrowRight:1,ArrowUp:-8,ArrowDown:8}[e.key];if(delta){e.preventDefault();b.querySelectorAll('.sq')[Math.max(0,Math.min(63,r*8+f+delta))]?.focus()}if(e.key==='Enter'||e.key===' '){e.preventDefault();click(name)}};b.append(d);if(focused===name)d.focus();
    }
  }
  function kingSq(c) { for (const row of g.board()) for (const p of row) if (p && p.type === 'k' && p.color === c) return p.square; }
  function canMove() { return !over && !thinking && (cfg.mode === 'two' || g.turn() === human); }
  function click(name) {
    if (!canMove()||$('#ov').classList.contains('show')) return;hintMove=null;
    const t = targets.filter((m) => m.to === name);
    if (sel && t.length) { if (t[0].promotion) return askPromotion(sel, name); return doMove(sel, name); }
    const p = g.get(name);
    if (p && p.color === g.turn() && name !== sel) { sel = name; targets = g.moves({ square: name, verbose: true }); } else { sel = null; targets = []; }
    refresh();
  }
  function askPromotion(from, to) {
    const c = g.turn();
    $('#ovc').innerHTML = `<h1>Promote your pawn</h1><p>Choose a new piece.</p><div class="promo">${['q', 'r', 'b', 'n'].map((t) => `<button data-t="${t}" aria-label="Promote to ${{q:'queen',r:'rook',b:'bishop',n:'knight'}[t]}">${img(c, t)}</button>`).join('')}</div>`;
    showOv(); $('#ovc').querySelectorAll('button').forEach((b) => b.onclick = () => { closeOv(); doMove(from, to, b.dataset.t); });
  }
  function doMove(from, to, promotion) {
    const m = g.move({ from, to, promotion }); if (!m) return;
    last = { from: m.from, to: m.to };hintMove=null; sel = null; targets = [];
    if (cfg.mode === 'two' && cfg.flip) flipped = g.turn() === 'b';
    refresh(); const ended = checkEnd();
    saveGame();if (!ended) { SND.play(m.promotion ? 'promote' : g.inCheck() ? 'check' : (m.flags.includes('k') || m.flags.includes('q')) ? 'castle' : m.captured ? 'capture' : 'move'); askComputer(); }
  }
  function checkEnd() {
    if (g.isCheckmate()) return end('Checkmate!', `${NAME[g.turn() === 'w' ? 'b' : 'w']} wins the game.`, g.turn() === 'w' ? 'b' : 'w');
    if (g.isStalemate()) return end('Stalemate', 'The player to move has no legal moves but is not in check. It is a draw.');
    if (g.isInsufficientMaterial()) return end('Draw', 'Neither side has enough pieces left to checkmate.');
    if (g.isThreefoldRepetition()) return end('Draw', 'The same position happened three times.');
    if (g.isDraw()) return end('Draw', 'Fifty moves passed with no capture or pawn move.');
    return false;
  }
  function end(title, msg, winner) {
    over = true;savedResult=msg;recordResult(winner);stopThinking();refresh();saveGame(); SND.play(!winner ? 'draw' : (cfg.mode === 'cpu' && winner !== human) ? 'lose' : 'win');
    let line = msg; if (cfg.mode === 'cpu' && winner) line += winner === human ? ' Well done, you beat the computer!' : ' Good try! Play again to get your revenge.';
    $('#ovc').innerHTML = `<h1>${winner ? '&#127942; ' : ''}${title}</h1><p>${line}</p><div class="row"><button class="btn" id="o-new">Play again</button><button class="btn alt" id="o-view">View board</button><button class="btn alt" id="o-menu">Menu</button></div>`;
    showOv();
    $('#o-new').onclick = () => newGame(); $('#o-view').onclick = closeOv; $('#o-menu').onclick = () => { closeOv(); showMenu(); };
    return true;
  }
  function closeOv(){ $('#ov').classList.remove('show');$('#ov').removeAttribute('aria-modal');}
  function showOv(){const ov=$('#ov');ov.classList.add('show');ov.setAttribute('role','dialog');ov.setAttribute('aria-modal','true');ov.setAttribute('aria-label',$('#ovc h1')?.textContent||'Chess');setTimeout(()=>$('#ovc button, #ovc select, #ovc input')?.focus(),0);}
  function confirmBox(title, msg, yes, fn, no) {
    $('#ovc').innerHTML = `<h1>${title}</h1><p>${msg}</p><div class="row"><button class="btn" id="c-y">${yes}</button><button class="btn alt" id="c-n">${no || 'Cancel'}</button></div>`;
    showOv(); $('#c-y').onclick = () => { closeOv(); fn(); }; $('#c-n').onclick = closeOv;
  }
  function material(c) { let s = 0; for (const row of g.board()) for (const p of row) if (p && p.color === c) s += PVAL[p.type]; return s; }

  $('#undo').onclick = () => {
    if (!g.history().length) return;retractResult();stopThinking();hintMove=null;savedResult=null;over = false; closeOv();
    g.undo(); if (cfg.mode === 'cpu') while (g.turn() !== human && g.history().length) g.undo();
    const h = g.history({ verbose: true }); last = h.length ? { from: h[h.length - 1].from, to: h[h.length - 1].to } : null; sel = null; targets = [];
    if (cfg.mode === 'two' && cfg.flip) flipped = g.turn() === 'b';
    refresh();saveGame();askComputer();
  };
  $('#resign').onclick = () => { if (over) return; const who = cfg.mode === 'cpu' ? human : g.turn();
    confirmBox('Resign?', `${cfg.mode === 'cpu' ? 'Give up this game' : NAME[who] + ' gives up'} and let ${NAME[who === 'w' ? 'b' : 'w']} win?`, 'Resign', () => end('Resigned', `${NAME[who]} resigned. ${NAME[who === 'w' ? 'b' : 'w']} wins.`, who === 'w' ? 'b' : 'w')); };
  $('#draw').onclick = () => {
    if (over || thinking) return;
    if (cfg.mode === 'two') return confirmBox('Draw offer', `${NAME[g.turn()]} offers a draw. ${NAME[g.turn() === 'w' ? 'b' : 'w']}, do you accept?`, 'Accept draw', () => end('Draw agreed', 'Both players agreed to a draw.'), 'Decline');
    const cc = human === 'w' ? 'b' : 'w', fair = g.history().length >= 30 && material(cc) <= material(human);
    if (fair) return end('Draw agreed', 'The computer accepted your draw offer.');
    $('#ovc').innerHTML = `<h1>Draw offer</h1><p>${g.history().length < 30 ? 'The computer says it is too early to draw. Keep playing!' : 'The computer thinks it is doing better and says no.'}</p><div class="row"><button class="btn" id="c-n">OK</button></div>`;
    showOv(); $('#c-n').onclick = closeOv;
  };

  function refresh() {
    render();
    const turn = g.turn(); let txt, warn = false;
    if (over) txt = savedResult|| (g.isCheckmate() ? `Checkmate! ${NAME[turn === 'w' ? 'b' : 'w']} wins.` : 'Game over.');
    else if (thinking) txt = !workerReady?'Preparing the computer…':pendingKind==='hint'?'Finding a hint…':'Computer is thinking…';
    else if (cfg.mode === 'two') txt = `${NAME[turn]} to move`;
    else txt = turn === human ? `Your turn (${NAME[human]})` : 'Computer to move';
    if (!over && g.inCheck()) { txt += ' - Check!'; warn = true; }
    $('#stxt').textContent = txt; $('#status').classList.toggle('warn', warn);
    const sd = $('#sdot'); sd.className = thinking ? 'spin' : 'dot ' + turn;
    // captured pieces and move list
    const cap={w:[],b:[]};for(const m of g.history({verbose:true}))if(m.captured)cap[m.color==='w'?'b':'w'].push(img(m.color==='w'?'b':'w',m.captured));
    const who = (c) => cfg.mode === 'cpu' ? (c === human ? 'You' : 'Computer') : NAME[c], lead = material('w') - material('b');
    $('#cw-who').textContent = who('w'); $('#cb-who').textContent = who('b');
    $('#cap-w').innerHTML = cap.b.join('') || '<span class="none">nothing yet</span>'; $('#cap-b').innerHTML = cap.w.join('') || '<span class="none">nothing yet</span>';
    $('#adv-w').textContent = lead > 0 ? '+' + lead : ''; $('#adv-b').textContent = lead < 0 ? '+' + (-lead) : ''
    const h = g.history(); let s = ''; for (let i = 0; i < h.length; i += 2) s += `<div class="move-row"><b>${i / 2 + 1}.</b><span>${h[i]}</span><span>${h[i + 1] || ''}</span></div>`;
    const hs = $('#hist'); hs.innerHTML = s || 'Moves will show here.'; hs.scrollTop = hs.scrollHeight;
    $('#menu-undo').disabled=$('#undo').disabled=!h.length;$('#menu-resign').disabled=over; $('#hint').disabled=!canMove();$('#draw').disabled=over||thinking;$('#resign').disabled=over;$('#game-summary').textContent=txt+' · '+(cfg.mode==='two'?'Local game':'Level '+cfg.level+' / 10');
  }
  function applyAppearance(){
    const colours={walnut:['#eadcbf','#80583e','#4c3021'],marble:['#e1e5dd','#607b79','#344c4b'],porcelain:['#f2eee1','#5e6b68','#d8d0bb']}[prefs.theme]||['#eadcbf','#80583e','#4c3021'];
    for(const [i,key]of ['--light-square','--dark-square','--wood-frame'].entries())document.documentElement.style.setProperty(key,colours[i]);
    document.body.classList.toggle('no-chess-tips',!prefs.tips);
    r3?.setAppearance?.(prefs);settings();if(g)render();
  }
  function saveGame(){
    if(!g||discardOnExit)return false;
    if(over){try{localStorage.removeItem('jifunze.chess.saved')}catch(_){}return true;}
    const ok=write('jifunze.chess.saved',{v:1,pgn:g.pgn(),fen:g.fen(),cfg:{...cfg},human,flipped,savedAt:Date.now()});
    $('#save-status').textContent=ok?'Game saved on this device.':'Saving is unavailable in this browser.';return ok;
  }
  function savedGame(){const save=read('jifunze.chess.saved',null);if(!save||save.v!==1||typeof save.fen!=='string'||typeof save.pgn!=='string')return null;try{const trial=new Chess();if(save.pgn)trial.loadPgn(save.pgn);if(trial.fen()!==save.fen||trial.isGameOver())return null;if(!save.cfg||!['cpu','two'].includes(save.cfg.mode)||!Number.isInteger(save.cfg.level)||!LEVELS[save.cfg.level]||!['w','b','r'].includes(save.cfg.colour)||!['w','b'].includes(save.human))return null;return save}catch(_){return null}}
  function updateResume(){const save=savedGame();$('#resume').hidden=!save;$('#save-info').textContent=save?'Your unfinished game is ready to continue.':'White moves first. Your progress saves automatically.';}
  function resumeGame(){const save=savedGame();if(!save)return;stopThinking();g=new Chess();if(save.pgn)g.loadPgn(save.pgn);Object.assign(cfg,save.cfg);resultConfig={...save.cfg};discardOnExit=false;human=save.human;flipped=!!save.flipped;gameId++;recordedResult=null;savedResult=null;over=false;hintMove=null;sel=null;targets=[];const h=g.history({verbose:true});last=h.length?{from:h.at(-1).from,to:h.at(-1).to}:null;closeOv();$('#menu').style.display='none';$('#game').classList.add('show');fit();setView(want3d,false);refresh();askComputer();}
  function stats(){const raw=read('jifunze.chess.statistics',{}),result={},number=v=>Number.isFinite(Number(v))?Math.max(0,Math.floor(Number(v))):0;for(let level=1;level<=10;level++){const row=raw[level]||{};result[level]={wins:number(row.wins),losses:number(row.losses),draws:number(row.draws),longestWins:number(row.longestWins),longestDraws:number(row.longestDraws),longestLosses:number(row.longestLosses),currentKind:['wins','losses','draws'].includes(row.currentKind)?row.currentKind:null,currentCount:number(row.currentCount)}}return result;}
  function recordResult(winner){const config=resultConfig||cfg;if(config.mode!=='cpu'||recordedResult)return;const results=stats(),key=!winner?'draws':winner===human?'wins':'losses',row=results[config.level];recordedResult={level:config.level,key,before:{...row}};row[key]++;row.currentCount=row.currentKind===key?row.currentCount+1:1;row.currentKind=key;const longest={wins:'longestWins',draws:'longestDraws',losses:'longestLosses'}[key];row[longest]=Math.max(row[longest],row.currentCount);write('jifunze.chess.statistics',results);}
  function retractResult(){if(!recordedResult)return;const results=stats();results[recordedResult.level]={...recordedResult.before};write('jifunze.chess.statistics',results);recordedResult=null;}
  function optionsDialog(){ return dialogs.options();
  }
  function appearanceDialog(){ return dialogs.appearance();
  }
  function statsDialog(){return dialogs.statistics();}

  function activeGame(){return !!g&&!over&&g.history().length>0;}
  function requestNewGame(mode){
    const requested={...(nextConfig||cfg),mode:mode||cfg.mode};
    const start=()=>{nextConfig=requested;newGame();};
    if(activeGame())confirmBox('Start a new game?','The unfinished computer game counts as a loss.','Start new game',start);else start();
  }
  function finishExit(save){
    if(save&&g&&!over&&!saveGame()){confirmBox('Saving is unavailable','The game could not be saved. You can keep playing, or exit without saving.','Exit without saving',()=>finishExit(false));return;}
    if(!save){if(activeGame())recordResult(human==='w'?'b':'w');discardOnExit=true;try{localStorage.removeItem('jifunze.chess.saved')}catch(_){}}
    stopThinking();closeOv();
    if(window.parent!==window)window.parent.postMessage({type:'chess-exit'},location.origin==='null'?'*':location.origin);else showMenu();
  }
  function requestExit(){if(!activeGame()||prefs.autoSave)finishExit(true);else dialogs.exit();}
  function applySettings(value){
    const previous={...prefs},config=value.config,configChanged=['mode','level','colour'].some(k=>config[k]!==cfg[k]),requiresNew=activeGame()&&configChanged,restartEmpty=!!g&&!over&&!g.history().length&&configChanged;
    Object.assign(prefs,value.prefs);SND.set(value.sound);sndLabel();cfg.flip=config.flip;
    if(requiresNew)nextConfig={...config};else{stopThinking();Object.assign(cfg,config);nextConfig=null;}
    closeOv();applyAppearance();levelUI();modeUI();
    const recreate=previous.smooth!==prefs.smooth||previous.detail!==prefs.detail;
    if(recreate)release3D();
    setView(value.view3d);if(r3){if(prefs.topDown)r3.topView();else if(previous.topDown)r3.resetView();}
    if(g){if(cfg.mode==='two'&&cfg.flip)flipped=g.turn()==='b';refresh();saveGame();if(!over&&!thinking)askComputer();}
    if(restartEmpty)newGame();else if(requiresNew)dialogs.changedSettings();
  }
  const dialogs=window.ChessDialogs.create({
    values:()=>({prefs:{...prefs},config:{...(nextConfig||cfg)},sound:SND.on,view3d:want3d}),
    show:html=>{$('#ovc').innerHTML=html;showOv();},close:closeOv,confirm:confirmBox,
    applySettings,appearance:value=>{Object.assign(prefs,value);applyAppearance();closeOv();},
    statistics:stats,clearStatistics:()=>write('jifunze.chess.statistics',{}),newGame,exit:finishExit,resume:resumeGame,
    autoContinue:on=>{prefs.autoContinue=on;settings();}
  });
  $('#menu-controls').onclick=()=>{prefs.controls=!prefs.controls;settings();syncViewUI();r3?.resize();};$('#menu-fullscreen').onclick=()=>{if(document.fullscreenElement)document.exitFullscreen?.();else document.documentElement.requestFullscreen?.().catch(()=>{});};
  $('#resume').onclick=resumeGame;$('#home-chess').onclick=e=>{e.preventDefault();showMenu()};$('#menu-new').onclick=()=>{$('#game-menu').open=false;requestNewGame('cpu')};$('#menu-friend').onclick=()=>{$('#game-menu').open=false;requestNewGame('two')};$('#menu-undo').onclick=()=>$('#undo').click();$('#menu-resign').onclick=()=>$('#resign').click();$('#menu-exit').onclick=()=>$('#exit').click();$('#options').onclick=optionsDialog;$('#appearance').onclick=appearanceDialog;$('#statistics').onclick=statsDialog;
  $('#help').onclick=()=>{$('#ovc').innerHTML='<h1>How to play</h1><div class="help-copy"><p>Protect your king and checkmate your opponent. White moves first.</p><ul><li>Click your piece, then a highlighted destination. Choose 2D board for keyboard play: arrow keys move between squares; Enter selects.</li><li>In 3D, drag an empty area to orbit and scroll to zoom. Reset camera returns to the player’s view.</li><li>A checked king must escape check. Castling, en passant and all four promotion choices follow the standard rules.</li><li>Undo takes back your turn against the computer. Hint suggests a legal move without playing it.</li><li>Use Game → Options to change the level or move assistance. Game → Appearance changes the set.</li><li>Your unfinished game saves automatically. Choose Continue saved game when you return.</li></ul></div><button class="btn" id="help-close">Back to the board</button>';$('#help-close').onclick=closeOv;showOv();};
  document.addEventListener('click',e=>{if(e.target.closest('.chess-menu button')||!e.target.closest('#game-menu'))$('#game-menu').open=false;});
  document.addEventListener('keydown',e=>{const ov=$('#ov');if(ov.classList.contains('show')){if(e.key==='Escape'){e.preventDefault();closeOv()}if(e.key==='Tab'){const buttons=[...$('#ovc').querySelectorAll('button,input,select')].filter(n=>!n.disabled),first=buttons[0],last=buttons.at(-1);if(e.shiftKey&&document.activeElement===first){e.preventDefault();last?.focus()}else if(!e.shiftKey&&document.activeElement===last){e.preventDefault();first?.focus()}}return}if(e.key==='F2'){e.preventDefault();$('#menu-new').click()}if(e.key==='F3'){e.preventDefault();$('#menu-friend').click()}if(e.key==='F4'){e.preventDefault();statsDialog()}if(e.key==='F5'){e.preventDefault();optionsDialog()}if(e.key==='F7'){e.preventDefault();appearanceDialog()}if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='z'&&g){e.preventDefault();$('#undo').click()}});
  addEventListener('pagehide',()=>{saveGame();stopThinking();worker?.terminate();worker=null});
  window.__chess = {refresh,get prefs(){return prefs},get pendingConfig(){return nextConfig},requestExit,statistics:stats,showMenu,saveGame,resumeGame,appearanceDialog,optionsDialog,statsDialog, get view3d() { return view3d; }, setView, get r3() { return r3; }, get game() { return g; }, cfg, click, doMove, get thinking() { return thinking; }, get over() { return over; }, newGame };
  window.addEventListener('message', (e) => { if(e.source!==window.parent||e.origin!==location.origin)return;if(e.data?.type==='chess-fit')fit();if(e.data?.type==='chess-request-exit')requestExit(); });
  applyAppearance();levelUI();pick('.col',cfg.colour);modeUI();updateResume();syncViewUI();fit();try{getWorker()}catch(_){}if(savedGame()){if(prefs.autoContinue)resumeGame();else dialogs.saved();}
})();
