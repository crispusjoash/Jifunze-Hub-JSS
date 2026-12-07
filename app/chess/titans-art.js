// Converted visual assets are optional. Rules and animation remain in the game.
import {BufferGeometry,Float32BufferAttribute,Texture,SRGBColorSpace} from 'three';
const dataCache=new Map(),imageCache=new Map(),NAMES=['pawn','rook','knight','bishop','queen','king','chessboard','chesstable','chesstrim'];
const base='assets/titans/';
export function selectArtQuality(){
  try{return JSON.parse(localStorage.getItem('jifunze.chess.settings')||'{}').detail==='low'?'low':'high'}catch(_){return 'high'}
}
export function loadGeometryData(quality){
  if(!dataCache.has(quality)){
    const abort=new AbortController(),timer=setTimeout(()=>abort.abort(),30000);
    const promise=fetch(base+'models-'+quality+'.json',{signal:abort.signal}).then(r=>{if(!r.ok)throw Error('Chess models unavailable');return r.json()}).then(data=>{
      if(data.source_units_per_square!==5||!NAMES.every(name=>Array.isArray(data.models?.[name])&&data.models[name].length))throw Error('Invalid chess models');
      return data;
    }).finally(()=>clearTimeout(timer)).catch(error=>{dataCache.delete(quality);throw error});
    dataCache.set(quality,promise);
  }
  return dataCache.get(quality);
}
export function createGeometrySet(data){
  const models={};
  for(const name of NAMES)models[name]=data.models[name].map(part=>{
    if(part.positions.length!==part.normals.length||part.positions.length/3!==part.uv.length/2||part.indices.length%3||part.indices.some(i=>i<0||i>=part.positions.length/3))throw Error('Invalid model geometry '+name);
    const geometry=new BufferGeometry();geometry.setAttribute('position',new Float32BufferAttribute(part.positions,3));geometry.setAttribute('normal',new Float32BufferAttribute(part.normals,3));geometry.setAttribute('uv',new Float32BufferAttribute(part.uv,2));geometry.setIndex(part.indices);geometry.scale(.2,.2,.2);geometry.computeBoundingBox();geometry.computeBoundingSphere();return geometry;
  });
  return {models,dispose(){for(const parts of Object.values(models))for(const geometry of parts)geometry.dispose()}};
}
export function loadTextureImage(name){
  if(!imageCache.has(name))imageCache.set(name,new Promise((resolve,reject)=>{
    const image=new Image(),timer=setTimeout(()=>{image.onload=image.onerror=null;reject(Error('Chess texture timed out: '+name));},30000);
    image.onload=async()=>{clearTimeout(timer);try{if(image.decode)await image.decode();resolve(image)}catch(error){reject(error)}};
    image.onerror=()=>{clearTimeout(timer);reject(Error('Chess texture unavailable: '+name))};image.src=base+'textures/'+name+'.png';
  }).catch(error=>{imageCache.delete(name);throw error}));
  return imageCache.get(name);
}
export function makeTexture(image,quality){
  let source=image;
  if(quality==='low'&&image.width>512){source=document.createElement('canvas');source.width=source.height=512;source.getContext('2d').drawImage(image,0,0,512,512);}
  const texture=new Texture(source);texture.colorSpace=SRGBColorSpace;texture.flipY=false;texture.needsUpdate=true;return texture;
}
