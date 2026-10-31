// 3D renderer for the chess page (another view of the same game state; all rules live in index.html / chess.js).
// Built from scratch with procedural geometry (lathe bodies, extruded knight head), so there are no model or texture files.
// Bundle: three.js (MIT, tree-shaken) + this file  ->  chess3d.js   (see ../vendor/LICENSES.md for the build command)
import {
  WebGLRenderer, Scene, PerspectiveCamera, Color, Fog, Vector2, Vector3, Raycaster, Group, Mesh, MeshStandardMaterial, MeshPhysicalMaterial, MeshBasicMaterial,
  BoxGeometry, PlaneGeometry, CircleGeometry, RingGeometry, SphereGeometry, LatheGeometry, ExtrudeGeometry, Shape, CanvasTexture, SRGBColorSpace, RepeatWrapping,
  AmbientLight, DirectionalLight, HemisphereLight, PMREMGenerator, PCFSoftShadowMap, ACESFilmicToneMapping, BackSide, DoubleSide,
} from 'three';

const FILES = 'abcdefgh';
const sqPos = (n) => new Vector3(FILES.indexOf(n[0]) - 3.5, 0, 3.5 - (+n[1] - 1));
const ease = (t) => (t < 0.5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2);

// ---------- piece geometry (units: one square = 1)
const BASE = [[0, 0], [0.37, 0], [0.39, 0.04], [0.37, 0.09], [0.31, 0.13], [0.27, 0.15]];
const PROFILE = {
  p: BASE.concat([[0.2, 0.22], [0.15, 0.4], [0.13, 0.52], [0.19, 0.56], [0.2, 0.6], [0.13, 0.64], [0.17, 0.72], [0.2, 0.82], [0.18, 0.92], [0.12, 1.0], [0.05, 1.04], [0, 1.05]]),
  r: BASE.concat([[0.25, 0.2], [0.2, 0.5], [0.2, 0.8], [0.27, 0.84], [0.3, 0.9], [0.3, 1.0], [0.24, 1.0], [0.24, 0.94], [0, 0.94]]),
  b: BASE.concat([[0.22, 0.2], [0.14, 0.45], [0.11, 0.6], [0.19, 0.64], [0.2, 0.7], [0.12, 0.74], [0.2, 0.9], [0.22, 1.05], [0.17, 1.2], [0.08, 1.32], [0.03, 1.38], [0, 1.38]]),
  q: BASE.concat([[0.26, 0.2], [0.16, 0.5], [0.13, 0.8], [0.22, 0.86], [0.24, 0.92], [0.17, 0.96], [0.15, 1.05], [0.24, 1.28], [0.3, 1.4], [0.28, 1.46], [0.2, 1.46], [0, 1.46]]),
  k: BASE.concat([[0.26, 0.2], [0.17, 0.5], [0.14, 0.85], [0.24, 0.92], [0.25, 1.0], [0.18, 1.04], [0.16, 1.15], [0.26, 1.38], [0.28, 1.5], [0.2, 1.52], [0, 1.52]]),
  n: BASE.concat([[0.26, 0.2], [0.22, 0.3], [0, 0.32]]),
};
const lathe = (pts) => new LatheGeometry(pts.map((p) => new Vector2(p[0], p[1])), 40);
const GEO = {};
function geo(t) {
  if (GEO[t]) return GEO[t];
  const parts = [lathe(PROFILE[t])];   // [geometry, x, y, z, rotY]
  const extra = [];
  const box = (w, h, d, x, y, z, ry) => { const g = new BoxGeometry(w, h, d); extra.push([g, x, y, z, ry || 0]); };
  const ball = (r, x, y, z) => { extra.push([new SphereGeometry(r, 14, 10), x, y, z, 0]); };
  if (t === 'r') for (let i = 0; i < 6; i++) { const a = (i / 6) * Math.PI * 2; box(0.12, 0.12, 0.1, Math.cos(a) * 0.27, 1.05, Math.sin(a) * 0.27, -a); }
  if (t === 'b') ball(0.07, 0, 1.42, 0);
  if (t === 'q') { for (let i = 0; i < 8; i++) { const a = (i / 8) * Math.PI * 2; ball(0.045, Math.cos(a) * 0.27, 1.5, Math.sin(a) * 0.27); } ball(0.08, 0, 1.58, 0); }
  if (t === 'k') { box(0.1, 0.42, 0.1, 0, 1.74, 0); box(0.3, 0.1, 0.1, 0, 1.8, 0); }
  if (t === 'n') {
    const s = new Shape(); s.moveTo(-0.26, 0.3);
    s.splineThru([new Vector2(-0.3, 0.6), new Vector2(-0.2, 0.9), new Vector2(-0.02, 1.1), new Vector2(0.05, 1.2), new Vector2(0.09, 1.06), new Vector2(0.24, 0.98), new Vector2(0.4, 0.8), new Vector2(0.4, 0.68), new Vector2(0.29, 0.64), new Vector2(0.15, 0.72), new Vector2(0.04, 0.62), new Vector2(0.14, 0.45), new Vector2(0.27, 0.3)]);
    s.lineTo(-0.26, 0.3);
    const eg = new ExtrudeGeometry(s, { depth: 0.26, bevelEnabled: true, bevelThickness: 0.07, bevelSize: 0.05, bevelSegments: 3, curveSegments: 14 });
    eg.translate(0, 0, -0.13); extra.push([eg, 0, 0, 0, 0]);
  }
  GEO[t] = { main: parts[0], extra };
  return GEO[t];
}

export function create(container, hooks) {
  let renderer;
  try {
    const probe = document.createElement('canvas');
    if (!(probe.getContext('webgl2') || probe.getContext('webgl'))) throw new Error('no webgl');
    renderer = new WebGLRenderer({ antialias: true, alpha: false, powerPreference: 'default' });
  } catch (e) { return null; }
  renderer.setPixelRatio(Math.min(devicePixelRatio || 1, 2));
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = PCFSoftShadowMap;
  renderer.toneMapping = ACESFilmicToneMapping; renderer.toneMappingExposure = 0.85;
  const cv = renderer.domElement; cv.style.cssText = 'display:block;width:100%;height:100%;touch-action:none;border-radius:6px'; container.append(cv);

  const scene = new Scene();
  const bg = document.createElement('canvas'); bg.width = 4; bg.height = 256; { const c = bg.getContext('2d'), gr = c.createLinearGradient(0, 0, 0, 256); gr.addColorStop(0, '#b7a4d6'); gr.addColorStop(1, '#4a3a6b'); c.fillStyle = gr; c.fillRect(0, 0, 4, 256); }
  const bgTex = new CanvasTexture(bg); bgTex.colorSpace = SRGBColorSpace; scene.background = bgTex;

  // soft studio reflections (generated, no image files)
  const envScene = new Scene(); envScene.add(new Mesh(new SphereGeometry(30, 24, 16), new MeshBasicMaterial({ color: new Color(0.55, 0.62, 0.7), side: BackSide })));
  [[0, 20, 6, 14, 6], [-18, 8, 6, 5, 12], [18, 8, -6, 5, 12]].forEach(([x, y, z, w, h]) => { const m = new Mesh(new PlaneGeometry(w, h), new MeshBasicMaterial({ color: new Color(7, 7, 6.6), side: DoubleSide })); m.position.set(x, y, z); m.lookAt(0, 0, 0); envScene.add(m); });
  const pm = new PMREMGenerator(renderer); scene.environment = pm.fromScene(envScene, 0.03).texture; pm.dispose();

  scene.add(new HemisphereLight(0xdfe8ff, 0x6b5a4a, 0.3));
  const sun = new DirectionalLight(0xfff1dc, 1.5); sun.position.set(-6, 13, 7); sun.castShadow = true;
  sun.shadow.mapSize.set(2048, 2048); Object.assign(sun.shadow.camera, { left: -8, right: 8, top: 8, bottom: -8, near: 4, far: 32 }); sun.shadow.bias = -0.0004; sun.shadow.normalBias = 0.02; sun.shadow.radius = 4;
  scene.add(sun);

  const camera = new PerspectiveCamera(33, 1, 0.5, 80);

  // ---------- board
  const tex = (draw) => { const c = document.createElement('canvas'); c.width = c.height = 256; draw(c.getContext('2d')); const t = new CanvasTexture(c); t.colorSpace = SRGBColorSpace; t.wrapS = t.wrapT = RepeatWrapping; return t; };
  const rnd = (() => { let s = 7; return () => ((s = (s * 16807) % 2147483647) / 2147483647); })();
  const marble = (base, vein) => tex((c) => { c.fillStyle = base; c.fillRect(0, 0, 256, 256); c.lineWidth = 1.4; for (let i = 0; i < 9; i++) { c.strokeStyle = vein; c.globalAlpha = 0.12 + rnd() * 0.18; c.beginPath(); let x = rnd() * 256, y = 0; c.moveTo(x, y); for (let k = 0; k < 6; k++) { x += (rnd() - 0.5) * 70; y += 45; c.lineTo(x, y); } c.stroke(); } c.globalAlpha = 1; });
  const wood = (base, grain) => tex((c) => { c.fillStyle = base; c.fillRect(0, 0, 256, 256); for (let i = 0; i < 70; i++) { c.strokeStyle = grain; c.globalAlpha = 0.07 + rnd() * 0.12; c.lineWidth = 1 + rnd() * 2; const y = rnd() * 256; c.beginPath(); c.moveTo(0, y); c.bezierCurveTo(80, y + (rnd() - 0.5) * 14, 170, y + (rnd() - 0.5) * 14, 256, y + (rnd() - 0.5) * 8); c.stroke(); } c.globalAlpha = 1; });
  const lightMat = new MeshStandardMaterial({ map: marble('#f0e4fb', '#c4a8e6'), roughness: 0.28, metalness: 0 });
  const darkMat = new MeshStandardMaterial({ map: marble('#8a5cc4', '#4a2a78'), roughness: 0.3, metalness: 0 });
  const frameMat = new MeshStandardMaterial({ map: wood('#3d1f66', '#1a0d33'), roughness: 0.4, metalness: 0 });
  const board = new Group(); scene.add(board);
  const tileGeo = new BoxGeometry(1, 0.2, 1), tiles = [], hl = {};
  for (let f = 0; f < 8; f++) for (let r = 0; r < 8; r++) {
    const n = FILES[f] + (r + 1), m = new Mesh(tileGeo, (f + r) % 2 ? lightMat : darkMat); m.position.set(f - 3.5, -0.1, 3.5 - r); m.receiveShadow = true; m.userData.sq = n; board.add(m); tiles.push(m);
  }
  const slab = new Mesh(new BoxGeometry(9.4, 0.5, 9.4), frameMat); slab.position.y = -0.4; slab.receiveShadow = true; board.add(slab);
  [[0, -4.35, 9.8, 0.62], [0, 4.35, 9.8, 0.62], [-4.35, 0, 0.62, 8.2], [4.35, 0, 0.62, 8.2]].forEach(([x, z, w, d]) => { const m = new Mesh(new BoxGeometry(w, 0.3, d), frameMat); m.position.set(x, -0.03, z); m.receiveShadow = true; m.castShadow = true; board.add(m); });
  const table = new Mesh(new PlaneGeometry(60, 60), new MeshStandardMaterial({ color: 0x3a2d55, roughness: 0.8 })); table.rotation.x = -Math.PI / 2; table.position.y = -0.66; table.receiveShadow = true; scene.add(table);

  // highlight overlays (one set per square, toggled)
  const ov = (c, a) => new MeshBasicMaterial({ color: c, transparent: true, opacity: a, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2 });
  const mLast = ov(0xffe83a, 0.5), mSel = ov(0xffe83a, 0.7), mDot = ov(0x102010, 0.38), mRing = ov(0x102010, 0.38);
  const chkTex = tex((c) => { const g = c.createRadialGradient(128, 128, 0, 128, 128, 128); g.addColorStop(0, 'rgba(255,30,20,.95)'); g.addColorStop(0.5, 'rgba(230,40,30,.7)'); g.addColorStop(1, 'rgba(230,40,30,0)'); c.fillStyle = g; c.fillRect(0, 0, 256, 256); });
  const mChk = new MeshBasicMaterial({ map: chkTex, transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -3 });
  const planeG = new PlaneGeometry(1, 1), dotG = new CircleGeometry(0.17, 24), ringG = new RingGeometry(0.36, 0.46, 32);
  for (const f of FILES) for (let r = 1; r <= 8; r++) {
    const n = f + r, p = sqPos(n), mk = (g, m) => { const x = new Mesh(g, m); x.rotation.x = -Math.PI / 2; x.position.set(p.x, 0.012, p.z); if (g === planeG && m === mChk) x.scale.setScalar(1.7); x.visible = false; x.renderOrder = 1; scene.add(x); return x; };
    hl[n] = { last: mk(planeG, mLast), sel: mk(planeG, mSel), chk: mk(planeG, mChk), dot: mk(dotG, mDot), ring: mk(ringG, mRing) };
  }

  // ---------- pieces
  const matW = new MeshPhysicalMaterial({ color: 0xe4d6b8, roughness: 0.4, metalness: 0, clearcoat: 0.6, clearcoatRoughness: 0.2, envMapIntensity: 0.45 });
  const matB = new MeshPhysicalMaterial({ color: 0x231a16, roughness: 0.28, metalness: 0.05, clearcoat: 1, clearcoatRoughness: 0.12, envMapIntensity: 0.8 });
  const piecesG = new Group(); scene.add(piecesG);
  let pieces = [];   // {m, sq, type, color, anim}
  function makePiece(type, color) {
    const G = geo(type), grp = new Group(), mat = color === 'w' ? matW : matB;
    const main = new Mesh(G.main, mat); main.castShadow = true; grp.add(main);
    G.extra.forEach(([g, x, y, z, ry]) => { const m = new Mesh(g, mat); m.position.set(x, y, z); m.rotation.y = ry; m.castShadow = true; grp.add(m); });
    if (type === 'n') grp.rotation.y = color === 'w' ? Math.PI / 4 : -3 * Math.PI / 4;
    const holder = new Group(); holder.add(grp); holder.scale.setScalar(0.95); return holder;
  }

  // ---------- camera (orbit with limits around the human side)
  const cam = { az: 0, azTarget: 0, off: 0, pol: 0.92, dist: 1, zoom: 1, aspect: 1 };
  function placeCamera() {
    const R = baseDist() * cam.zoom, a = cam.az + cam.off, sp = Math.sin(cam.pol), cp = Math.cos(cam.pol);
    camera.position.set(Math.sin(a) * R * sp, R * cp, Math.cos(a) * R * sp); camera.lookAt(0, -0.05, 0);
  }
  const baseDist = () => Math.max(13, 10.7 / (0.595 * Math.max(0.35, cam.aspect)));

  // ---------- render loop (only runs while something moves)
  let running = false, dirty = true, slowFrames = 0, lastT = 0, dead = false;
  function frame(t) {
    running = false; if (dead) return;
    const dt = lastT ? Math.min(100, t - lastT) : 16; lastT = t; let moving = false;
    if (Math.abs(cam.azTarget - cam.az) > 0.002) { cam.az += (cam.azTarget - cam.az) * Math.min(1, dt / 160); moving = true; } else cam.az = cam.azTarget;
    for (const p of pieces.slice()) {
      const a = p.anim; if (!a) continue; moving = true;
      const u = Math.min(1, (t - a.t0) / a.dur), e = ease(u);
      if (a.kind === 'move') { p.m.position.lerpVectors(a.from, a.to, e); p.m.position.y = Math.sin(Math.PI * u) * a.lift; if (u >= 1) { p.m.position.copy(a.to); p.anim = null; } }
      else { // captured: fly off the board and shrink
        p.m.position.lerpVectors(a.from, a.to, e); p.m.position.y = Math.sin(Math.PI * Math.min(1, u * 1.2)) * 1.6; p.m.scale.setScalar(0.95 * (1 - e * 0.9)); p.m.rotation.y += dt * 0.008;
        if (u >= 1) { piecesG.remove(p.m); pieces = pieces.filter((q) => q !== p); }
      }
    }
    placeCamera(); renderer.render(scene, camera); dirty = false;
    if (moving) { slowFrames = dt > 70 ? slowFrames + 1 : Math.max(0, slowFrames - 2); if (slowFrames > 30 && hooks.onSlow) { hooks.onSlow(); slowFrames = -999; } kick(); } else lastT = 0;
  }
  function kick() { if (!running && !dead) { running = true; requestAnimationFrame(frame); } }

  // ---------- state sync
  let cur = { sel: null, targets: [], last: null, check: null, flipped: false };
  function update(st) {
    cur = st; setFlipped(st.flipped);
    const want = new Map(st.pieces.map((p) => [p.sq, p])); const now = performance.now();
    const leftM = pieces.filter((p) => !p.gone), keep = [], loose = [];
    for (const p of leftM) { const w = want.get(p.sq); if (w && w.type === p.type && w.color === p.color) { keep.push(p); want.delete(p.sq); } else loose.push(p); }
    const needs = [...want.values()], used = new Set();
    // pair leftover pieces with leftover wanted squares (move, castling rook, undo, en passant, promotion)
    const take = (p, hint) => { let best = null, bd = 1e9; for (const w of needs) { if (used.has(w) || w.type !== p.type || w.color !== p.color) continue; const d = hint && hint === w.sq ? -1 : sqPos(w.sq).distanceTo(sqPos(p.sq)); if (d < bd) { bd = d; best = w; } } return best; };
    const order = loose.slice().sort((a, b) => (st.last && a.sq === st.last.from ? -1 : 0) - (st.last && b.sq === st.last.from ? -1 : 0));
    for (const p of order) {
      const w = take(p, st.last && p.sq === st.last.from ? st.last.to : null);
      if (w) { used.add(w); const from = p.m.position.clone(), to = sqPos(w.sq); p.sq = w.sq; p.m.userData.sq = w.sq; p.anim = { kind: 'move', from, to, t0: now, dur: p.type === 'n' ? 480 : 420, lift: p.type === 'n' ? 0.9 : 0.45 }; keep.push(p); }
      else { const out = sqPos(p.sq), side = out.x >= 0 ? 1 : -1; p.gone = true; p.anim = { kind: 'cap', from: p.m.position.clone(), to: new Vector3(side * 6.6, 0, out.z), t0: now + 180, dur: 520 }; }
    }
    for (const w of needs) if (!used.has(w)) {   // new piece (new game, promotion)
      const m = makePiece(w.type, w.color); m.position.copy(sqPos(w.sq)); m.userData.sq = w.sq; piecesG.add(m); keep.push({ m, sq: w.sq, type: w.type, color: w.color, anim: null });
    }
    pieces = keep.concat(pieces.filter((p) => p.gone));
    for (const n in hl) { const h = hl[n], isT = st.targets.find((t) => t.to === n); h.last.visible = !!st.last && (n === st.last.from || n === st.last.to); h.sel.visible = n === st.sel; h.chk.visible = n === st.check; h.dot.visible = !!isT && !isT.cap; h.ring.visible = !!isT && isT.cap; }
    dirty = true; kick();
  }
  function setFlipped(f) { const t = f ? Math.PI : 0; if (Math.abs(cam.azTarget - t) > 0.01) { cam.azTarget = t; cam.off = 0; cam.pol = 0.92; kick(); } }

  // ---------- input: tap/click to pick, drag to orbit, wheel to zoom
  const ray = new Raycaster(), ptr = new Vector2(); let down = null;
  function pick(ev) {
    const r = cv.getBoundingClientRect(); ptr.set(((ev.clientX - r.left) / r.width) * 2 - 1, -((ev.clientY - r.top) / r.height) * 2 + 1); ray.setFromCamera(ptr, camera);
    const hits = ray.intersectObjects(piecesG.children.filter((c) => !pieces.some((p) => p.m === c && p.gone)).concat(tiles), true);
    for (const h of hits) { let o = h.object; while (o && !o.userData.sq) o = o.parent; if (o) return o.userData.sq; }
    return null;
  }
  cv.addEventListener('pointerdown', (e) => { down = { x: e.clientX, y: e.clientY, lx: e.clientX, ly: e.clientY, moved: false }; try { cv.setPointerCapture(e.pointerId); } catch (_) {} });
  cv.addEventListener('pointermove', (e) => {
    if (!down) return; if (Math.hypot(e.clientX - down.x, e.clientY - down.y) > 6) down.moved = true;
    if (down.moved) { cam.off = Math.max(-1.1, Math.min(1.1, cam.off - (e.clientX - down.lx) * 0.009)); cam.pol = Math.max(0.3, Math.min(1.32, cam.pol - (e.clientY - down.ly) * 0.007)); kick(); }
    down.lx = e.clientX; down.ly = e.clientY;
  });
  cv.addEventListener('pointerup', (e) => { const d = down; down = null; if (d && !d.moved) { const n = pick(e); if (n && hooks.onSquare) hooks.onSquare(n); } });
  cv.addEventListener('pointercancel', () => { down = null; });
  cv.addEventListener('wheel', (e) => { e.preventDefault(); cam.zoom = Math.max(0.6, Math.min(1.3, cam.zoom * (e.deltaY > 0 ? 1.06 : 0.94))); kick(); }, { passive: false });

  function resize() {
    const w = Math.max(40, container.clientWidth), h = Math.max(40, container.clientHeight); renderer.setSize(w, h, false); cam.aspect = w / h; camera.aspect = w / h; camera.updateProjectionMatrix(); dirty = true; kick();
  }
  const ro = new ResizeObserver(resize); ro.observe(container); resize(); placeCamera();
  cv.addEventListener('webglcontextlost', (e) => { e.preventDefault(); if (hooks.onSlow) hooks.onSlow(); });

  return {
    update, resize, canvas: cv, turnView() { setFlipped(cam.azTarget < 1); }, resetView() { cam.off = 0; cam.pol = 0.92; cam.zoom = 1; kick(); },
    get animating() { return running; },
    destroy() { dead = true; ro.disconnect(); renderer.dispose(); cv.remove(); },
  };
}
