// 3D renderer for the chess page (another view of the same game state; all rules live in index.html / chess.js).
// Uses locally converted Chess Titans artwork when available, with a procedural fallback.
// Bundle: three.js (MIT, tree-shaken) + this file  ->  chess3d.js   (see ../vendor/LICENSES.md for the build command)
import * as THREE from 'three';
import {createNativeMaterial,configureNativeAlbedo,loadNativeCube,createNativeBackdrop,createNativeShadow,createNativeReflectionPass} from './titans-shaders.js';
import {
  WebGLRenderer, Scene, PerspectiveCamera, Color, Fog, Vector2, Vector3, Raycaster, Group, Mesh, MeshStandardMaterial, MeshPhysicalMaterial, MeshBasicMaterial,
  BoxGeometry, PlaneGeometry, CircleGeometry, RingGeometry, SphereGeometry, LatheGeometry, ExtrudeGeometry, Shape, CanvasTexture, SRGBColorSpace, RepeatWrapping,
  AmbientLight, DirectionalLight, HemisphereLight, PMREMGenerator, PCFSoftShadowMap, ACESFilmicToneMapping, BackSide, DoubleSide, ShadowMaterial,
} from 'three';
import {selectArtQuality,loadGeometryData,createGeometrySet,loadTextureImage,makeTexture} from './titans-art.js';

const FILES = 'abcdefgh';
const sqPos = (n) => new Vector3(FILES.indexOf(n[0]) - 3.5, 0, 3.5 - (+n[1] - 1));
const ease = (t) => (t < 0.5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2);

// ---------- piece geometry (units: one square = 1)
const BASE = [[0, 0], [0.37, 0], [0.39, 0.04], [0.37, 0.09], [0.31, 0.13], [0.27, 0.15]];
const PROFILE = {
  p: BASE.concat([[0.2, 0.22], [0.15, 0.4], [0.13, 0.52], [0.19, 0.56], [0.2, 0.6], [0.13, 0.64], [0.17, 0.72], [0.2, 0.82], [0.18, 0.92], [0.12, 1.0], [0.05, 1.04], [0, 1.05]]),
  r: BASE.concat([[0.25, 0.2], [0.2, 0.5], [0.2, 0.8], [0.27, 0.84], [0.3, 0.9], [0.3, 1.0], [0.24, 1.0], [0.24, 0.94], [0, 0.94]]),
  b: BASE.concat([[0.22,0.2],[0.14,0.45],[0.11,0.6],[0.19,0.64],[0.2,0.7],[0.12,0.77],[0,0.78]]),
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
  if(t==='b'){const shape=new Shape();shape.moveTo(-.15,.79);shape.bezierCurveTo(-.3,1.01,-.13,1.25,0,1.39);shape.bezierCurveTo(.04,1.35,.1,1.28,.13,1.22);shape.lineTo(-.035,1.03);shape.lineTo(.025,.98);shape.lineTo(.18,1.15);shape.bezierCurveTo(.28,.96,.22,.85,.15,.79);shape.closePath();const mitre=new ExtrudeGeometry(shape,{depth:.22,bevelEnabled:true,bevelThickness:.035,bevelSize:.025,bevelSegments:3,curveSegments:20});mitre.translate(0,0,-.11);extra.push([mitre,0,0,0,0]);ball(.045,0,1.43,0);}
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
  const artQuality=hooks.artQuality||selectArtQuality();
  let renderer;
  try {
    const probe = document.createElement('canvas');
    if (!(probe.getContext('webgl2') || probe.getContext('webgl'))) throw new Error('no webgl');
    renderer = new WebGLRenderer({ antialias:hooks.antialias!==false,preserveDrawingBuffer:true,alpha:false, powerPreference: 'default' });
  } catch (e) { return null; }
  renderer.setPixelRatio(Math.min(devicePixelRatio || 1, artQuality==='low'?1.5:2));
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = PCFSoftShadowMap;
  renderer.toneMapping = ACESFilmicToneMapping; renderer.toneMappingExposure = 1.05;renderer.outputColorSpace=SRGBColorSpace;
  const cv = renderer.domElement; cv.style.cssText = 'display:block;width:100%;height:100%;touch-action:none;border-radius:6px'; container.append(cv);

  const scene = new Scene();
  const bg = document.createElement('canvas'); bg.width = 4; bg.height = 256; { const c = bg.getContext('2d'), gr = c.createLinearGradient(0, 0, 0, 256); gr.addColorStop(0, '#c2d1d5'); gr.addColorStop(1, '#607d88'); c.fillStyle = gr; c.fillRect(0, 0, 4, 256); }
  const bgTex = new CanvasTexture(bg); bgTex.colorSpace = SRGBColorSpace; scene.background = bgTex;scene.fog=new Fog(0x8ba0a7,25,65);

  // soft studio reflections (generated, no image files)
  const envScene = new Scene(); envScene.add(new Mesh(new SphereGeometry(30, 24, 16), new MeshBasicMaterial({ color: new Color(0.55, 0.62, 0.7), side: BackSide })));
  [[0, 20, 6, 14, 6], [-18, 8, 6, 5, 12], [18, 8, -6, 5, 12]].forEach(([x, y, z, w, h]) => { const m = new Mesh(new PlaneGeometry(w, h), new MeshBasicMaterial({ color: new Color(7, 7, 6.6), side: DoubleSide })); m.position.set(x, y, z); m.lookAt(0, 0, 0); envScene.add(m); });
  const pm = new PMREMGenerator(renderer); scene.environment = pm.fromScene(envScene, 0.03).texture; pm.dispose();

  scene.add(new HemisphereLight(0xdfe8ff, 0x737365, 0.8));
  const sun = new DirectionalLight(0xfff1dc, 2.0); sun.position.set(-6, 13, 7); sun.castShadow = true;
  sun.shadow.mapSize.set(artQuality==='low'?1024:2048,artQuality==='low'?1024:2048); Object.assign(sun.shadow.camera, { left: -8, right: 8, top: 8, bottom: -8, near: 4, far: 32 }); sun.shadow.bias = -0.0004; sun.shadow.normalBias = 0.02; sun.shadow.radius = 4;
  scene.add(sun);

  const camera = new PerspectiveCamera(32, 1, 0.5, 80);

  // ---------- board
  const tex = (draw) => { const c = document.createElement('canvas'); c.width = c.height = 256; draw(c.getContext('2d')); const t = new CanvasTexture(c); t.colorSpace = SRGBColorSpace; t.wrapS = t.wrapT = RepeatWrapping; return t; };
  const rnd = (() => { let s = 7; return () => ((s = (s * 16807) % 2147483647) / 2147483647); })();
  const marble = (base, vein) => tex((c) => { c.fillStyle = base; c.fillRect(0, 0, 256, 256); c.lineWidth = 1.4; for (let i = 0; i < 9; i++) { c.strokeStyle = vein; c.globalAlpha = 0.12 + rnd() * 0.18; c.beginPath(); let x = rnd() * 256, y = 0; c.moveTo(x, y); for (let k = 0; k < 6; k++) { x += (rnd() - 0.5) * 70; y += 45; c.lineTo(x, y); } c.stroke(); } c.globalAlpha = 1; });
  const wood = (base, grain) => tex((c) => { c.fillStyle = base; c.fillRect(0, 0, 256, 256); for (let i = 0; i < 70; i++) { c.strokeStyle = grain; c.globalAlpha = 0.07 + rnd() * 0.12; c.lineWidth = 1 + rnd() * 2; const y = rnd() * 256; c.beginPath(); c.moveTo(0, y); c.bezierCurveTo(80, y + (rnd() - 0.5) * 14, 170, y + (rnd() - 0.5) * 14, 256, y + (rnd() - 0.5) * 8); c.stroke(); } c.globalAlpha = 1; });
  const lightMat = new MeshStandardMaterial({ map: wood('#e6d6b4','#b6a078'), roughness: 0.28, metalness: 0 });
  const darkMat = new MeshStandardMaterial({ map: wood('#795239','#35251d'), roughness: 0.3, metalness: 0 });
  const frameMat = new MeshStandardMaterial({ map: wood('#4b3022','#201912'), roughness: 0.4, metalness: 0 });
  const board = new Group(); scene.add(board);
  const tileGeo = new BoxGeometry(1, 0.2, 1), tiles = [], hl = {};
  for (let f = 0; f < 8; f++) for (let r = 0; r < 8; r++) {
    const n = FILES[f] + (r + 1), m = new Mesh(tileGeo, (f + r) % 2 ? lightMat : darkMat); m.position.set(f - 3.5, -0.1, 3.5 - r); m.receiveShadow = true; m.userData.sq = n; board.add(m); tiles.push(m);
  }
  const slab = new Mesh(new BoxGeometry(9.4, 0.5, 9.4), frameMat); slab.position.y = -0.4; slab.receiveShadow = true; board.add(slab);
  [[0, -4.35, 9.8, 0.62], [0, 4.35, 9.8, 0.62], [-4.35, 0, 0.62, 8.2], [4.35, 0, 0.62, 8.2]].forEach(([x, z, w, d]) => { const m = new Mesh(new BoxGeometry(w, 0.3, d), frameMat); m.position.set(x, -0.03, z); m.receiveShadow = true; m.castShadow = true; board.add(m); });
  const table = new Mesh(new PlaneGeometry(60, 60), new MeshStandardMaterial({ color: 0x879b9f, roughness: 0.8 })); table.rotation.x = -Math.PI / 2; table.position.y = -0.66; table.receiveShadow = true; scene.add(table);

  const coordinateGroup=new Group();scene.add(coordinateGroup);
  function label(text,x,z,reverse=false){const c=document.createElement('canvas');c.width=c.height=128;const g=c.getContext('2d');g.font='600 91px Georgia';g.textAlign='center';g.textBaseline='middle';g.fillStyle='#f3e3bd';g.fillText(text,64,65);const texture=new CanvasTexture(c);texture.colorSpace=SRGBColorSpace;const mesh=new Mesh(new PlaneGeometry(.31,.31),new MeshBasicMaterial({map:texture,transparent:true,depthWrite:false}));mesh.rotation.x=-Math.PI/2;if(reverse)mesh.rotateZ(Math.PI);mesh.position.set(x,.135,z);coordinateGroup.add(mesh);}
  for(let i=0;i<8;i++){label(FILES[i],i-3.5,4.35);label(FILES[i],i-3.5,-4.35,true);label(String(i+1),-4.35,3.5-i);label(String(i+1),4.35,3.5-i,true);}
  const themes={walnut:[wood('#eadcbf','#b59d74'),wood('#80583e','#35251d'),wood('#4c3021','#1c1713')],marble:[marble('#e1e5dd','#6f8d86'),marble('#607b79','#203f3b'),marble('#344c4b','#152c2b')],oak:[wood('#eddbad','#ba9960'),wood('#9a7246','#6a4328'),wood('#67432c','#302416')]};
  const finishes={porcelain:[0xf1e6cf,0x29282b,0,.35],glass:[0xc3cdd8,0x303843,.82,.23],ivory:[0xf1e6cf,0x29282b,0,.35],wood:[0xd9b57b,0x643e29,0,.38],silver:[0xc3cdd8,0x303843,.82,.23]};
  let appearance={theme:'walnut',pieces:'wood',animations:true,coordinates:true};
  function setAppearance(options){appearance={...appearance,...options};const textures=themes[appearance.theme]||themes.walnut;[lightMat,darkMat,frameMat].forEach((m,i)=>{m.map=textures[i];m.needsUpdate=true});const finish=finishes[appearance.pieces]||finishes.ivory;for(const [i,m]of [matW,matB].entries()){m.map=null;m.color.setHex(finish[i]);m.metalness=finish[2];m.roughness=finish[3];m.needsUpdate=true;}animations=appearance.animations!==false;coordinates=appearance.coordinates!==false;coordinateGroup.visible=coordinates;if(options.topDown!==undefined){cam.off=0;cam.pol=options.topDown?.12:.64;}if(originalGeometry)applyOriginalAppearance();kick();}

  // highlight overlays (one set per square, toggled)
  const ov = (c, a) => new MeshBasicMaterial({ color: c, transparent: true, opacity: a, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2 });
  let mLast = ov(0xffe83a, 0.5), mSel = ov(0xffe83a, 0.7), mDot = ov(0x58b7e8, 0.65), mRing = ov(0x58b7e8, 0.75),mHint=ov(0x52b8ec,.4),mHover=ov(0xffffff,.18);
  let mLastSource=mLast,mLastTarget=mLast,nativeOverlays=false;
  const chkTex = tex((c) => { const g = c.createRadialGradient(128, 128, 0, 128, 128, 128); g.addColorStop(0, 'rgba(255,30,20,.95)'); g.addColorStop(0.5, 'rgba(230,40,30,.7)'); g.addColorStop(1, 'rgba(230,40,30,0)'); c.fillStyle = g; c.fillRect(0, 0, 256, 256); });
  const mChk = new MeshBasicMaterial({ map: chkTex, transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -3 });
  const planeG = new PlaneGeometry(1, 1), dotG = new CircleGeometry(0.17, 24), ringG = new RingGeometry(0.36, 0.46, 32);
  for (const f of FILES) for (let r = 1; r <= 8; r++) {
    const n = f + r, p = sqPos(n), mk = (g, m) => { const x = new Mesh(g, m); x.rotation.x = -Math.PI / 2; x.position.set(p.x, 0.012, p.z); if (g === planeG && m === mChk) x.scale.setScalar(1.7); x.visible = false; x.renderOrder = 1; scene.add(x); return x; };
    hl[n] = { last: mk(planeG, mLast), sel: mk(planeG, mSel), chk: mk(planeG, mChk), dot: mk(dotG, mDot), ring: mk(ringG, mRing),hint:mk(planeG,mHint),hover:mk(planeG,mHover) };
  }

  // ---------- pieces
  const matW = new MeshPhysicalMaterial({ color: 0xf0e6ce, roughness: 0.4, metalness: 0, clearcoat: 0.6, clearcoatRoughness: 0.2, envMapIntensity: 0.45 });
  const matB = new MeshPhysicalMaterial({ color: 0x29282b, roughness: 0.28, metalness: 0.05, clearcoat: 1, clearcoatRoughness: 0.12, envMapIntensity: 0.8 });
  const piecesG = new Group(); scene.add(piecesG);
  const capturedG=new Group();scene.add(capturedG);let captured=[];
  let animations=true,coordinates=true;let pieces = [];   // {m, sq, type, color, anim}
  let originalGeometry=null,originalActive=false,originalBoard=null,appearanceTicket=0,artSource='loading',artError=null;
  const originalTextures=new Map(),originalMaterials=[];let nativeMaterials=[],nativePieceMaterials={},nativeReflection=null,nativeBackdrop=null,nativeEnvironment=null,environmentPromise=null,contactShadowTexture=null;const nativeShadows=new Map(),shadowGroup=new Group(),flatMaterials=new Map();scene.add(shadowGroup);
  const pieceName={p:'pawn',r:'rook',n:'knight',b:'bishop',q:'queen',k:'king'};
  let originalBoardMat=new MeshBasicMaterial({toneMapped:false}),originalTableMat=new MeshBasicMaterial({toneMapped:false}),originalTrimMat=new MeshBasicMaterial({color:0x999480,toneMapped:false});originalMaterials.push(originalBoardMat,originalTableMat,originalTrimMat);
  const pickMaterial=new MeshBasicMaterial({transparent:true,opacity:0,depthWrite:false});
  function originalMesh(name,material){const group=new Group();group.name=name;for(const geometry of originalGeometry.models[name]){const mesh=new Mesh(geometry,material);mesh.castShadow=!!pieceName[name];group.add(mesh);}return group;}
  function pieceBody(type,color){
    const material=originalActive&&nativePieceMaterials[color]?nativePieceMaterials[color]:color==='w'?matW:matB;
    if(originalActive&&appearance.pieces==='flat'&&originalTextures.has('flat')){const key=color+type;let material=flatMaterials.get(key);if(!material){const index=['p','n','b','r','q','k'].indexOf(type)+(color==='b'?6:0),map=originalTextures.get('flat').clone();map.flipY=true;map.repeat.set(.25,.25);map.offset.set((index%4)/4,1-(Math.floor(index/4)+1)/4);map.needsUpdate=true;material=new THREE.SpriteMaterial({map,transparent:true,alphaTest:.03,depthWrite:true,toneMapped:false});flatMaterials.set(key,material);}const sprite=new THREE.Sprite(material);sprite.position.y=.55;sprite.scale.set(1.02,1.1,1);return sprite;}
    if(originalActive){const group=originalMesh(pieceName[type],material);group.traverse(m=>{if(m.isMesh)m.castShadow=true});if(type==='n')group.rotation.y=color==='w'?0:Math.PI;return group;}
    const G = geo(type), grp = new Group(), mat = color === 'w' ? matW : matB;
    const main = new Mesh(G.main, mat); main.castShadow = true; grp.add(main);
    G.extra.forEach(([g, x, y, z, ry]) => { const m = new Mesh(g, mat); m.position.set(x, y, z); m.rotation.y = ry; m.castShadow = true; grp.add(m); });
    if (type === 'n') grp.rotation.y = color === 'w' ? Math.PI / 4 : -3 * Math.PI / 4;
    return grp;
  }
  function makePiece(type,color){const holder=new Group();holder.add(pieceBody(type,color));holder.userData.baseScale=originalActive?1:.95;holder.scale.setScalar(holder.userData.baseScale);return holder;}
  function capturePosition(color,index){return new Vector3((color==='b'?-1:1)*(4.65+Math.floor(index/8)*.78),0,(index%8-3.5)*.85);}
  function syncCaptured(records,newGame=false,force=false){
    const previous=new Map(captured.map(p=>[p.id,p])),counts={w:0,b:0},next=[];
    for(const record of records){let p=previous.get(record.id);const slot=counts[record.color]++;
      if(!p){const m=makePiece(record.type,record.color);m.scale.multiplyScalar(.84);capturedG.add(m);p={...record,m};p.appearAt=!newGame&&records.length===captured.length+1&&animations?performance.now()+540:0;}
      if(force){p.m.clear();p.m.add(pieceBody(p.type,p.color));p.m.userData.baseScale=originalActive?1:.95;p.m.scale.setScalar(p.m.userData.baseScale*.84);}
      p.m.position.copy(capturePosition(p.color,slot));p.m.visible=!p.appearAt||!animations;p.slot=slot;next.push(p);previous.delete(record.id);
    }
    for(const p of previous.values())capturedG.remove(p.m);captured=next;
  }
  function activateOriginal(active){
    if(originalActive===active)return;originalActive=active;
    if(originalBoard)originalBoard.visible=active;
    for(const mesh of board.children)if(tiles.includes(mesh)){const [f,r]=[FILES.indexOf(mesh.userData.sq[0]),+mesh.userData.sq[1]-1];mesh.material=active?pickMaterial:(f+r)%2?lightMat:darkMat;}else mesh.visible=!active;
    table.visible=!active;
    syncCaptured(captured.map(({id,type,color})=>({id,type,color})),true,true);
    for(const p of pieces)if(!p.gone){const base=p.m.userData.baseScale||.95,scale=p.m.scale.x/base;p.m.clear();p.m.add(pieceBody(p.type,p.color));p.m.userData.baseScale=active?1:.95;p.m.scale.setScalar(scale*p.m.userData.baseScale);}
    kick();
  }
  function textureFor(name,image){if(!originalTextures.has(name)){const texture=configureNativeAlbedo(THREE,makeTexture(image,artQuality));texture.anisotropy=Math.min(16,renderer.capabilities.getMaxAnisotropy());originalTextures.set(name,texture);}return originalTextures.get(name);}
  async function environmentCube(){
    if(!environmentPromise){let timer;environmentPromise=Promise.race([loadNativeCube(THREE,'assets/titans/cubemaps/frosted',{name:'frosted'}),new Promise((_,reject)=>{timer=setTimeout(()=>reject(Error('Environment texture timed out')),30000)})]).then(texture=>{if(dead||contextLost){texture.dispose();return null;}return nativeEnvironment=texture;}).finally(()=>clearTimeout(timer)).catch(error=>{environmentPromise=null;throw error});}return environmentPromise;
  }
  async function applyOriginalAppearance(){
    const ticket=++appearanceTicket,options={...appearance},surface=options.theme==='marble'?'marble':options.theme==='porcelain'?'porcelain':'wood',style=options.pieces==='flat'?'porcelain':options.pieces==='glass'?'glass':options.pieces==='wood'?'wood':'porcelain';
    const names=['board'+surface,'table'+surface,'back'+surface,'shadow','action','select','lastmovesource','lastmovetarget','check',...(style==='wood'?['woodlight','wooddark']:style==='glass'?['glasslight','glassdark']:[]),...(options.pieces==='flat'?['flat']:[])];
    try{
      const [images,environment]=await Promise.all([Promise.all(names.map(loadTextureImage)),options.gloss!==false?environmentCube():Promise.resolve(nativeEnvironment)]);if(dead||contextLost||ticket!==appearanceTicket)return;
      const textures=Object.fromEntries(names.map((name,i)=>[name,textureFor(name,images[i])]));contactShadowTexture=textures.shadow;
      if(!nativeOverlays){
        const mapped=texture=>{const m=new MeshBasicMaterial({map:texture,transparent:true,depthWrite:false,toneMapped:false,polygonOffset:true,polygonOffsetFactor:-2});originalMaterials.push(m);return m;};
        const tile=(x,y,frame=false)=>{const canvas=document.createElement('canvas');canvas.width=canvas.height=256;const ctx=canvas.getContext('2d');ctx.drawImage(images[names.indexOf('action')],x,y,128,128,0,0,256,256);if(frame)ctx.drawImage(images[names.indexOf('select')],0,0,256,256);const texture=new CanvasTexture(canvas);texture.colorSpace=THREE.NoColorSpace;originalTextures.set('overlay-'+x+'-'+y+'-'+frame,texture);return texture;};
        mLastSource=mapped(textures.lastmovesource);mLastTarget=mapped(textures.lastmovetarget);mSel=mapped(tile(0,0,true));mDot=mapped(tile(128,0));mRing=mDot;
        const checkMaterial=mapped(textures.check);for(const h of Object.values(hl)){h.sel.material=mSel;h.dot.material=mDot;h.dot.geometry=planeG;h.dot.scale.setScalar(.85);h.ring.material=mRing;h.ring.geometry=planeG;h.ring.scale.setScalar(.95);h.chk.material=checkMaterial;h.chk.scale.setScalar(1);}
        nativeOverlays=true;
      }

      if(!nativeReflection)nativeReflection=createNativeReflectionPass(THREE,{width:Math.max(1,cv.width),height:Math.max(1,cv.height)});
      const common={style,environment,reflection:nativeReflection.texture,environmentEnabled:options.gloss!==false&&!!environment,reflectionsEnabled:options.reflections!==false};
      const oldMaterials=nativeMaterials;
      nativePieceMaterials={w:createNativeMaterial(THREE,{...common,color:'white',albedo:style==='wood'?textures.woodlight:style==='glass'?textures.glasslight:null}),b:createNativeMaterial(THREE,{...common,color:'black',albedo:style==='wood'?textures.wooddark:style==='glass'?textures.glassdark:null})};
      originalBoardMat=createNativeMaterial(THREE,{...common,kind:'board',albedo:textures['board'+surface]});originalTableMat=createNativeMaterial(THREE,{...common,kind:'table',albedo:textures['table'+surface]});originalTrimMat=createNativeMaterial(THREE,{...common,kind:'trim'});
      nativeMaterials=[nativePieceMaterials.w,nativePieceMaterials.b,originalBoardMat,originalTableMat,originalTrimMat];
      if(!originalBoard){originalBoard=new Group();const top=originalMesh('chessboard',originalBoardMat),base=originalMesh('chesstable',originalTableMat),trim=originalMesh('chesstrim',originalTrimMat);base.position.y=-.004;top.position.y=.001;originalBoard.add(base,top,trim);scene.add(originalBoard);}
      for(const[name,material]of [['chessboard',originalBoardMat],['chesstable',originalTableMat],['chesstrim',originalTrimMat]])originalBoard.getObjectByName(name).traverse(m=>{if(m.isMesh)m.material=material});
      if(nativeBackdrop){scene.remove(nativeBackdrop);nativeBackdrop.geometry.dispose();nativeBackdrop.material.dispose();}
      nativeBackdrop=createNativeBackdrop(THREE,textures['back'+surface]);scene.add(nativeBackdrop);scene.background=null;scene.fog=null;renderer.outputColorSpace=THREE.LinearSRGBColorSpace;renderer.toneMapping=THREE.NoToneMapping;sun.castShadow=false;
      activateOriginal(true);
      for(const p of pieces){p.m.clear();p.m.add(pieceBody(p.type,p.color));}
      syncCaptured(captured.map(({id,type,color})=>({id,type,color})),true,true);
      for(const material of oldMaterials)material.dispose();
      artSource='titans';artError=null;resize();kick();
    }catch(error){if(dead||contextLost||ticket!==appearanceTicket)return;artSource='procedural';artError=error.message;activateOriginal(false);if(nativeBackdrop){scene.remove(nativeBackdrop);nativeBackdrop.geometry.dispose();nativeBackdrop.material.dispose();nativeBackdrop=null;}shadowGroup.visible=false;renderer.outputColorSpace=SRGBColorSpace;renderer.toneMapping=ACESFilmicToneMapping;sun.castShadow=true;scene.background=bgTex;kick();}
  }
  function renderScene(){
    if(gpuUnavailable())return;
    shadowGroup.visible=originalActive;
    if(originalActive&&contactShadowTexture){const used=new Set();for(const p of [...pieces,...captured]){if(!p.m.visible)continue;used.add(p.m);let shadow=nativeShadows.get(p.m);if(!shadow){shadow=createNativeShadow(THREE,contactShadowTexture);nativeShadows.set(p.m,shadow);shadowGroup.add(shadow);}shadow.position.set(p.m.position.x,.006,p.m.position.z);shadow.scale.setScalar(p.m.scale.x);shadow.material.opacity=Math.max(.15,1-p.m.position.y*.25);}for(const[holder,shadow]of nativeShadows)if(!used.has(holder)){shadowGroup.remove(shadow);shadow.geometry.dispose();shadow.material.dispose();nativeShadows.delete(holder);}}
    scene.updateMatrixWorld(true);if(originalActive&&nativeReflection&&appearance.reflections!==false)nativeReflection.render(renderer,[...piecesG.children,...capturedG.children].filter(m=>m.visible),camera);renderer.render(scene,camera);
  }

  // ---------- camera (orbit with limits around the human side)
  const cam = { az: 0, azTarget: 0, off: 0, pol: 0.64, dist: 1, zoom: 1, aspect: 1 };
  function placeCamera() {
    const R = baseDist() * cam.zoom, a = cam.az + cam.off, sp = Math.sin(cam.pol), cp = Math.cos(cam.pol);
    camera.position.set(Math.sin(a) * R * sp, R * cp+.45, Math.cos(a) * R * sp); camera.lookAt(0, .45, 0);
  }
  // Fit the playable board, tall pieces and both capture rows. The decorative
  // table may extend below the view, as it does in the original game.
  const baseDist=()=>{const a=cam.az+cam.off,sp=Math.sin(cam.pol),cp=Math.cos(cam.pol),sa=Math.sin(a),ca=Math.cos(a),tan=Math.tan(camera.fov*Math.PI/360);let distance=0;
    const points=[];for(const x of [-4.05,4.05])for(const z of [-4.05,4.05])for(const h of [0,2.1])points.push([x,h,z]);
    for(const color of ['w','b'])for(let i=0;i<15;i++){const p=capturePosition(color,i);for(const x of [p.x-.42,p.x+.42])for(const z of [p.z-.42,p.z+.42])for(const h of [0,(i<8?1.12:2.1)*.84])points.push([x,h,z]);}
    for(const [x,height,z]of points){const y=height-.45,depth=x*sa*sp+y*cp+z*ca*sp,right=x*ca-z*sa,up=-x*sa*cp+y*sp-z*ca*cp;distance=Math.max(distance,depth+Math.max(Math.abs(up)/(tan*.94),Math.abs(right)/(tan*Math.max(.2,cam.aspect)*.94)));}return distance;
  };

  // ---------- render loop (only runs while something moves)
  let running = false, dirty = true, slowFrames = 0, lastT = 0, dead = false, contextLost = false;
  // WebGL can become lost before its DOM event reaches the renderer. Avoid
  // queued work in that interval, when GL shader-info calls return null.
  function gpuUnavailable(){return dead||contextLost||renderer.getContext().isContextLost();}
  function frame(t) {
    running = false; if (gpuUnavailable()) return;
    const dt = lastT ? Math.min(100, t - lastT) : 16; lastT = t; let moving = false;
    if (animations&&Math.abs(cam.azTarget - cam.az) > 0.002) { cam.az += (cam.azTarget - cam.az) * Math.min(1, dt / 160); moving = true; } else cam.az = cam.azTarget;
    if(cam.returning){const target=appearance.topDown?.12:.64,factor=animations?Math.min(1,dt/130):1;cam.off*=1-factor;cam.pol+=(target-cam.pol)*factor;if(Math.abs(cam.off)<.002&&Math.abs(cam.pol-target)<.002){cam.off=0;cam.pol=target;cam.returning=false;}else moving=true;}
    for (const p of pieces.slice()) {
      const a = p.anim; if (!a) continue; moving = true;
      const u = animations?Math.max(0,Math.min(1,(t-a.t0)/a.dur)):1, e = ease(u);
      if (a.kind === 'move') { p.m.position.lerpVectors(a.from, a.to, e); p.m.position.y = Math.sin(Math.PI * u) * a.lift; if (u >= 1) { p.m.position.copy(a.to); p.anim = null; } }
      else { // captured: fly off the board and shrink
        p.m.position.lerpVectors(a.from, a.to, e); p.m.position.y = Math.sin(Math.PI * Math.min(1, u * 1.2)) * .24; p.m.scale.setScalar((p.m.userData.baseScale||.95) * (1 - e * 0.9));
        if (u >= 1) { piecesG.remove(p.m); pieces = pieces.filter((q) => q !== p); }
      }
    }
    for(const p of captured)if(p.appearAt){if(!animations||t>=p.appearAt){p.m.visible=true;p.appearAt=0;}else moving=true;}
    placeCamera(); renderScene(); dirty = false;
    if (moving) { slowFrames = dt > 70 ? slowFrames + 1 : Math.max(0, slowFrames - 2); if (slowFrames > 30 && hooks.onSlow) { hooks.onSlow(); slowFrames = -999; } kick(); } else lastT = 0;
  }
  function kick() { if (!running && !gpuUnavailable()) { running = true; requestAnimationFrame(frame); } }

  // ---------- state sync
  let cur = { sel: null, targets: [], last: null, check: null, flipped: false };
  function update(st) {
    const newGame=st.gameId!==cur.gameId;if(newGame){for(const p of pieces)piecesG.remove(p.m);pieces=[];cam.az=cam.azTarget=st.flipped?Math.PI:0;cam.off=0;cam.zoom=1;cam.pol=appearance.topDown?.12:.64;}syncCaptured(st.captures||[],newGame);cur = st; setFlipped(st.flipped);
    const want = new Map(st.pieces.map((p) => [p.sq, p])); const now = performance.now();
    const leftM = pieces.filter((p) => !p.gone), keep = [], loose = [];
    for (const p of leftM) { const w = want.get(p.sq); if (w && w.type === p.type && w.color === p.color) { keep.push(p); want.delete(p.sq); } else loose.push(p); }
    const needs = [...want.values()], used = new Set();
    // pair leftover pieces with leftover wanted squares (move, castling rook, undo, en passant, promotion)
    const take = (p, hint) => { let best = null, bd = 1e9; for (const w of needs) { if (used.has(w) || w.type !== p.type || w.color !== p.color) continue; const d = hint && hint === w.sq ? -1 : sqPos(w.sq).distanceTo(sqPos(p.sq)); if (d < bd) { bd = d; best = w; } } return best; };
    const order = loose.slice().sort((a, b) => (st.last && a.sq === st.last.from ? -1 : 0) - (st.last && b.sq === st.last.from ? -1 : 0));
    for (const p of order) {
      const w = take(p, st.last && p.sq === st.last.from ? st.last.to : null);
      if (w) { used.add(w); const from = p.m.position.clone(), to = sqPos(w.sq); p.sq = w.sq; p.m.userData.sq = w.sq; p.anim = { kind: 'move', from, to, t0: now, dur:p.type==='n'?440:340,lift:p.type==='n'?.6:.08 }; keep.push(p); }
      else { const out = sqPos(p.sq), side = out.x >= 0 ? 1 : -1; p.gone = true; p.anim = { kind: 'cap', from: p.m.position.clone(), to: new Vector3(side * 6.6, 0, out.z), t0: now + 180, dur: 360 }; }
    }
    for (const w of needs) if (!used.has(w)) {   // new piece (new game, promotion)
      const m = makePiece(w.type, w.color); m.position.copy(sqPos(w.sq)); m.userData.sq = w.sq; piecesG.add(m); keep.push({ m, sq: w.sq, type: w.type, color: w.color, anim: null });
    }
    pieces = keep.concat(pieces.filter((p) => p.gone));
    for (const n in hl) { const h = hl[n], isT = st.targets.find((t) => t.to === n); h.last.material=st.last&&n===st.last.from?mLastSource:mLastTarget;h.last.visible = !!st.last && (n === st.last.from || n === st.last.to); h.sel.visible = n === st.sel; h.chk.visible = n === st.check; h.dot.visible = !!isT && !isT.cap; h.ring.visible = !!isT && isT.cap;h.hint.visible=st.hint?.to===n; }
    dirty = true; kick();
  }
  function setFlipped(f) { const t = f ? Math.PI : 0; if (Math.abs(cam.azTarget - t) > 0.01) { cam.azTarget = t; cam.off = 0; cam.pol = appearance.topDown?.12:.64; kick(); } }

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
    if(!down){const square=pick(e);for(const [name,h]of Object.entries(hl))h.hover.visible=name===square;cv.style.cursor=square?'pointer':'grab';kick();return;}if (Math.hypot(e.clientX - down.x, e.clientY - down.y) > 6) down.moved = true;
    if (down.moved) {cam.returning=false; cam.off = Math.max(-Math.PI, Math.min(Math.PI, cam.off - (e.clientX - down.lx) * 0.009)); cam.pol = Math.max(0.3, Math.min(1.32, cam.pol - (e.clientY - down.ly) * 0.007)); kick(); }
    down.lx = e.clientX; down.ly = e.clientY;
  });
  cv.addEventListener('pointerup', (e) => { const d = down; down = null; if(d?.moved&&appearance.returnCamera!==false){cam.returning=true;kick();}if (d && !d.moved) { const n = pick(e); if (n && hooks.onSquare) hooks.onSquare(n); } });
  cv.addEventListener('pointerleave',()=>{for(const h of Object.values(hl))h.hover.visible=false;kick();});
  cv.addEventListener('pointercancel', () => { down = null; });
  cv.addEventListener('wheel', (e) => { e.preventDefault(); cam.zoom = Math.max(0.6, Math.min(1.3, cam.zoom * (e.deltaY > 0 ? 1.06 : 0.94))); kick(); }, { passive: false });

  function resize() {
    if (gpuUnavailable()) return;
    const w = Math.max(40, container.clientWidth), h = Math.max(40, container.clientHeight); renderer.setPixelRatio(Math.min(devicePixelRatio||1,appearance.quality==='low'?1:appearance.quality==='balanced'?1.5:2));renderer.setSize(w, h, false);if(nativeReflection){const ratio=Math.min(1,2048/Math.max(cv.width,cv.height));nativeReflection.resize(Math.max(1,Math.round(cv.width*ratio)),Math.max(1,Math.round(cv.height*ratio)));}cam.aspect = w / h; camera.aspect = w / h; camera.updateProjectionMatrix(); dirty = true; kick();
  }
  const ro = new ResizeObserver(resize); ro.observe(container); resize(); placeCamera();
  const onContextLost = (e) => {
    e.preventDefault(); contextLost = true; running = false; down = null;
    if (hooks.onUnavailable) hooks.onUnavailable(); else hooks.onSlow?.();
  };
  cv.addEventListener('webglcontextlost', onContextLost);
  const artReady=loadGeometryData(artQuality).then(data=>{if(dead||contextLost)return;originalGeometry=createGeometrySet(data);return applyOriginalAppearance();}).catch(error=>{if(dead||contextLost)return;artSource='procedural';artError=error.message;});

  return {
    update,resize,canvas:cv,renderNow(){if(gpuUnavailable())return;placeCamera();renderScene();},setAppearance,topView(){appearance.topDown=true;cam.returning=false;cam.off=0;cam.pol=.12;cam.zoom=1.12;kick();}, turnView() { setFlipped(cam.azTarget < 1); }, resetView() {appearance.topDown=false;cam.returning=false;cam.off = 0; cam.pol = 0.64; cam.zoom = 1; kick(); },
    get available(){return !dead && !contextLost;},
    get artState(){return {source:artSource,quality:artQuality,materials:originalActive?'original-shader-port':'procedural',environmentActive:originalActive&&appearance.gloss!==false&&!!nativeEnvironment,environmentMipLevels:nativeEnvironment?.userData.mipLevels||0,environmentPacked:!!nativeEnvironment?.userData.packedPNGBytesPreserved,reflections:appearance.reflections!==false,gloss:appearance.gloss!==false,error:artError,models:originalGeometry?Object.keys(originalGeometry.models):[],triangles:renderer.info.render.triangles,drawCalls:renderer.info.render.calls};},get artReady(){return artReady;},
    get capturedState(){return captured.map(p=>({id:p.id,type:p.type,color:p.color,slot:p.slot,x:p.m.position.x,z:p.m.position.z,visible:p.m.visible}));},get animating(){return running;},squareScreen(n,height=.05){const p=sqPos(n);p.y=height;p.project(camera);const r=cv.getBoundingClientRect();return {x:r.left+(p.x+1)*r.width/2,y:r.top+(1-p.y)*r.height/2};},get cameraState(){return {...cam}},
    destroy() { if(dead)return;dead = true; running = false;appearanceTicket++; ro.disconnect(); cv.removeEventListener('webglcontextlost',onContextLost);nativeReflection?.dispose();nativeEnvironment?.dispose();for(const m of nativeMaterials)m.dispose();for(const m of flatMaterials.values()){m.map.dispose();m.dispose();}for(const shadow of nativeShadows.values()){shadow.geometry.dispose();shadow.material.dispose();}if(nativeBackdrop){nativeBackdrop.geometry.dispose();nativeBackdrop.material.dispose();}originalGeometry?.dispose();for(const texture of originalTextures.values())texture.dispose();for(const material of originalMaterials)material.dispose();pickMaterial.dispose();renderer.dispose(); cv.remove(); },
  };
}
