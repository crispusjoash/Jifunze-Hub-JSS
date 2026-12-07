// Algebraic GLSL port of the supplied Media/Shaders/{MeshCommon,MeshWood,
// MeshPorcelain,MeshGlass,SkyBox}.fx shader techniques. This does not recover
// unknown runtime overrides or claim pixel equivalence to Direct3D 9.
export const nativeStyles={
 porcelain:{white:{ka:[.317,.317,.317],kd:[.651,.651,.651],refl:.08},black:{ka:[.035,.045,.055],kd:[.165,.165,.165],refl:.17},pieceAlbedo:false,environmentTextureAmount:1},
 wood:{white:{ka:[.317,.317,.317],kd:[.8,.8,.8],refl:.10},black:{ka:[.32,.25,.22],kd:[1,1,1],refl:.14},pieceAlbedo:true,environmentTextureAmount:1},
 glass:{white:{ka:[.26,.26,.29],kd:[.82,.82,.85],refl:.33},black:{ka:[.2,.2,.2],kd:[.45,.45,.45],refl:.14},pieceAlbedo:true,environmentTextureAmount:.6}
};
export const nativeDefaults={worldLight:[.259,.966,0],trimColor:[.6,.58,.5],environmentContribution:.25,reflectionStrength:.25,trimReflectionStrength:.45,tableEnvironmentContribution:.0325};
export const cubeFaceOrder=['px','nx','py','ny','pz','nz'];
const cubePackCache=new Map();
export const nativeFlatCells={white:{pawn:0,knight:1,bishop:2,rook:3,queen:4,king:5},black:{pawn:6,knight:7,bishop:8,rook:9,queen:10,king:11}};
export function nativeFlatCell(color,piece){const index=nativeFlatCells[color]?.[piece];if(index===undefined)throw Error('Unknown flat piece');return {index,column:index%4,row:Math.floor(index/4),cellPixels:128,atlasPixels:512,cssBackgroundSize:'400% 400%',cssBackgroundPosition:((index%4)/3*100)+'% '+(Math.floor(index/4)/3*100)+'%'};}
export async function loadNativeCube(THREE,baseURL,{name='frosted',sampler='environment'}={}){
 if(!['aurora','checker','frosted','stars'].includes(name))throw Error('Unknown recovered cube '+name);
 const levels=['checker','frosted'].includes(name)?9:1,url=baseURL.replace(/\/$/,'')+'/packed.json';
 if(!cubePackCache.has(url))cubePackCache.set(url,(async()=>{
  const abort=new AbortController(),timer=setTimeout(()=>abort.abort(),30000);let pack;
  try{const response=await fetch(url,{signal:abort.signal});if(!response.ok)throw Error('Recovered environment unavailable');pack=await response.json();}finally{clearTimeout(timer);}
  if(pack.format!=='chess-titans-cube-png-v1'||pack.name!==name||pack.mipLevels!==levels||JSON.stringify(pack.faceOrder)!==JSON.stringify(cubeFaceOrder)||pack.levels?.length!==levels)throw Error('Invalid recovered environment pack');
  return Promise.all(pack.levels.map((entries,level)=>{
   if(entries.length!==6)throw Error('Environment mip lacks six faces');
   return Promise.all(entries.map((entry,index)=>new Promise((resolve,reject)=>{
    if(entry.face!==cubeFaceOrder[index]||!/^data:image\/png;base64,/.test(entry.data)||entry.width!==Math.max(1,256>>level)||entry.height!==entry.width){reject(Error('Invalid environment face/mip'));return;}
    const image=new Image(),deadline=setTimeout(()=>{image.onload=image.onerror=null;reject(Error('Environment PNG decode timed out'));},30000);
    image.onload=async()=>{try{if(image.decode)await image.decode();if(image.naturalWidth!==entry.width||image.naturalHeight!==entry.height)throw Error('Environment image dimensions changed');clearTimeout(deadline);resolve(image)}catch(error){clearTimeout(deadline);reject(error)}};
    image.onerror=()=>{clearTimeout(deadline);reject(Error('Recovered environment PNG failed'))};image.src=entry.data;
   })));
  }));
 })().catch(error=>{cubePackCache.delete(url);throw error}));
 const images=await cubePackCache.get(url);
 const texture=new THREE.CubeTexture(images[0]);texture.colorSpace=THREE.NoColorSpace;texture.flipY=false;texture.generateMipmaps=false;
 // Three r160's uncompressed cube mipmap array excludes the base level.
 texture.mipmaps=images.slice(1).map(image=>({image}));texture.magFilter=THREE.LinearFilter;
 texture.minFilter=levels===1?THREE.LinearFilter:sampler==='sky'?THREE.LinearMipmapLinearFilter:THREE.LinearMipmapNearestFilter;
 texture.needsUpdate=true;texture.userData={sourceDDS:name+'.dds',faceOrder:cubeFaceOrder,mipLevels:levels,sourceMipChainPreserved:true,packedPNGBytesPreserved:true,worldBasisVerified:false};return texture;
}
const vertexShader=`
uniform vec3 uKa;
uniform vec3 uKd;
uniform vec3 uWorldLight;
uniform bool uPiece;
uniform bool uEnvironmentEnabled;
uniform mat3 uEnvironmentBasis;
varying vec3 vDiffuse;
varying vec2 vUV;
varying vec3 vEnvDirection;
varying vec3 vReflection;
void main(){
 vec4 viewPos=modelViewMatrix*vec4(position,1.0);
 vec4 clip=projectionMatrix*viewPos;
 gl_Position=clip;
 // The original multiplies normals by WorldView, then normalizes; it does
 // not use inverse transpose. Geometry/caller transforms must preserve that.
 vec3 viewNormal=normalize(mat3(modelViewMatrix)*normal);
 vec3 light=mat3(viewMatrix)*uWorldLight;
 float ndotl=clamp(dot(viewNormal,light),0.0,1.0);
 vDiffuse=uPiece?uKa+uKd*ndotl:vec3(1.0);
 vUV=uv;
 // D3D's source Y coordinate is 0.5-clip.y/(2*w). OpenGL render-target
 // coordinates have the opposite vertical origin; the port uses + here.
 vReflection=vec3(clip.xy*.5+clip.ww*.5,clip.w);
 if(uEnvironmentEnabled){
  vec3 reflected=reflect(normalize(viewPos.xyz),viewNormal);
  // Transpose of the orthonormal view rotation equals ViewInv's rotation.
  vec3 worldReflected=vec3(dot(reflected,viewMatrix[0].xyz),dot(reflected,viewMatrix[1].xyz),dot(reflected,viewMatrix[2].xyz));
  vEnvDirection=uEnvironmentBasis*worldReflected;
 }else vEnvDirection=vec3(0.0,1.0,0.0);
}`;
const fragmentShader=`
precision highp float;
uniform int uKind;
uniform bool uAlbedoEnabled;
uniform bool uEnvironmentEnabled;
uniform bool uReflectionsEnabled;
uniform bool uReflectionFlipY;
uniform sampler2D uAlbedoTexture;
uniform samplerCube uEnvTexture;
#if TITANS_KIND == 1 || TITANS_KIND == 3
uniform sampler2D uReflTexture;
#endif
uniform float uAlpha;
uniform float uPieceReflection;
uniform float uEnvironmentTextureAmount;
uniform float uEnvironmentContribution;
uniform float uReflectionStrength;
uniform float uTrimReflectionStrength;
uniform vec3 uTrimColor;
varying vec3 vDiffuse;
varying vec2 vUV;
varying vec3 vEnvDirection;
varying vec3 vReflection;
void main(){
 vec3 env=vec3(0.0);
 if(uEnvironmentEnabled)env=textureCube(uEnvTexture,vEnvDirection).rgb;
#if TITANS_KIND == 0
 {
  vec3 albedo=vec3(1.0);
  if(uAlbedoEnabled){albedo=texture2D(uAlbedoTexture,vUV).rgb;if(uEnvironmentEnabled)albedo*=uEnvironmentTextureAmount;}
  // Original techniques compile ps_1_1/ps_1_4. Their COLOR0 input is
  // saturated before use by the pixel shader (Direct3D 9 register contract).
  vec3 color=clamp(vDiffuse,0.0,1.0)*albedo;
  if(uEnvironmentEnabled)color+=env*uPieceReflection;
  gl_FragColor=vec4(color,uAlpha);
 }
#else
 {
  vec3 albedo=uKind==3?uTrimColor:texture2D(uAlbedoTexture,vUV).rgb;
  vec3 color=albedo;
  // TablePS explicitly ignores the planar-reflection flag.
#if TITANS_KIND == 1 || TITANS_KIND == 3
  if(uReflectionsEnabled){
   vec2 reflUV=vReflection.xy/vReflection.z;
   if(uReflectionFlipY)reflUV.y=1.0-reflUV.y;
   vec4 reflection=texture2D(uReflTexture,reflUV);
   float strength=uKind==3?uTrimReflectionStrength:uReflectionStrength;
   color=mix(albedo,reflection.rgb,reflection.a*strength);
  }
#endif
  if(uEnvironmentEnabled)color+=env*(uKind==2?.0325:uEnvironmentContribution);
  gl_FragColor=vec4(color,1.0);
 }
#endif
}`;
export function configureNativeAlbedo(THREE,texture){
 // Source effects do not declare sRGB sampling/writes. Raw unorm sampling is
 // the faithful source-default interpretation; native runtime overrides remain
 // a separate unknown. Do not apply this to unrelated UI textures.
 texture.colorSpace=THREE.NoColorSpace;texture.wrapS=texture.wrapT=THREE.RepeatWrapping;
 texture.minFilter=THREE.LinearMipmapLinearFilter;texture.magFilter=THREE.LinearFilter;
 texture.needsUpdate=true;return texture;
}
export function createNativeMaterial(THREE,{kind='piece',style='porcelain',color='white',albedo=null,environment=null,reflection=null,alpha=1,environmentBasis=null,environmentEnabled=!!environment,reflectionsEnabled=!!reflection,reflectionFlipY=false,environmentContribution=.25,reflectionStrength=.25,trimReflectionStrength=.45}={}){
 const definition=nativeStyles[style];if(!definition)throw Error('Unknown native style '+style);
 const values=definition[color];if(!values)throw Error('Unknown piece colour '+color);
 const kindIndex={piece:0,board:1,table:2,trim:3}[kind];if(kindIndex===undefined)throw Error('Unknown native material kind '+kind);
 // PiecePS and TablePS do not consume the planar-reflection sampler in the
 // original effects. Separate compiled variants preserve that boundary and
 // eliminate any framebuffer/sampler alias even in aggressive WebGL drivers.
 const material=new THREE.ShaderMaterial({name:'ChessTitansNative-'+kind+'-'+style+'-'+color,defines:{TITANS_KIND:kindIndex},vertexShader,fragmentShader,uniforms:{
  uKind:{value:{piece:0,board:1,table:2,trim:3}[kind]},uPiece:{value:kind==='piece'},
  uKa:{value:new THREE.Vector3(...values.ka)},uKd:{value:new THREE.Vector3(...values.kd)},uWorldLight:{value:new THREE.Vector3(...nativeDefaults.worldLight)},
  uEnvironmentBasis:{value:environmentBasis||new THREE.Matrix3()},
  uAlbedoEnabled:{value:definition.pieceAlbedo},uEnvironmentEnabled:{value:environmentEnabled},uReflectionsEnabled:{value:reflectionsEnabled},uReflectionFlipY:{value:reflectionFlipY},
  uAlbedoTexture:{value:albedo},uEnvTexture:{value:environment},uReflTexture:{value:reflection},uAlpha:{value:alpha},uPieceReflection:{value:values.refl},uEnvironmentTextureAmount:{value:definition.environmentTextureAmount},
  uEnvironmentContribution:{value:environmentContribution},uReflectionStrength:{value:reflectionStrength},uTrimReflectionStrength:{value:trimReflectionStrength},uTrimColor:{value:new THREE.Vector3(...nativeDefaults.trimColor)}
 },transparent:kind==='piece',depthTest:true,depthWrite:true,toneMapped:false});
 material.opacity=alpha;
 material.userData.titansNativeShader={source:'operator-supplied original Media/Shaders/*.fx',kind,style,color,known:'ported shader-technique equations and source constants',unknown:'runtime uniform overrides, render-target setup, gamma-state overrides and selected effect technique'};
 return material;
}
export function syncNativeAlpha(material){if(material?.uniforms?.uAlpha)material.uniforms.uAlpha.value=material.opacity;}
export function createNativeShadow(THREE,texture,{size=1,opacity=1}={}){
 // TWorldDecal: unlit texture, source-alpha blending, Z test/write disabled.
 // Size and gradient-alpha modulation are caller-controlled runtime unknowns.
 const material=new THREE.MeshBasicMaterial({map:texture,transparent:true,opacity,depthTest:false,depthWrite:false,toneMapped:false});
 const mesh=new THREE.Mesh(new THREE.PlaneGeometry(size,size),material);mesh.rotation.x=-Math.PI/2;mesh.renderOrder=-1;return mesh;
}
export function createNativeBackdrop(THREE,texture){
 const material=new THREE.ShaderMaterial({name:'ChessTitansNativeBackdrop',uniforms:{uTexture:{value:texture}},vertexShader:'varying vec2 vUV;void main(){gl_Position=vec4(position.xy,1.0,1.0);vUV=vec2(uv.x,1.0-uv.y);}',fragmentShader:'uniform sampler2D uTexture;varying vec2 vUV;void main(){gl_FragColor=vec4(texture2D(uTexture,vUV).rgb,1.0);}',depthTest:false,depthWrite:false,toneMapped:false});
 const mesh=new THREE.Mesh(new THREE.PlaneGeometry(2,2),material);mesh.frustumCulled=false;mesh.renderOrder=-10000;return mesh;
}
export function createNativeSky(THREE,cubeTexture,{environmentBasis=null}={}){
 const material=new THREE.ShaderMaterial({name:'ChessTitansNativeSky',uniforms:{uSkyTexture:{value:cubeTexture},uProjectionInverse:{value:new THREE.Matrix4()},uViewInverse:{value:new THREE.Matrix4()},uEnvironmentBasis:{value:environmentBasis||new THREE.Matrix3()}},vertexShader:`
 uniform mat4 uProjectionInverse;uniform mat4 uViewInverse;varying vec3 vDirection;
 void main(){vec4 clip=vec4(position.xy,1.0,1.0);gl_Position=clip;vec4 view=uProjectionInverse*clip;vDirection=normalize(mat3(uViewInverse)*(view.xyz/view.w));}
 `,fragmentShader:`precision highp float;uniform samplerCube uSkyTexture;uniform mat3 uEnvironmentBasis;varying vec3 vDirection;void main(){gl_FragColor=vec4(textureCube(uSkyTexture,uEnvironmentBasis*vDirection).rgb,1.0);}`,depthTest:false,depthWrite:false,toneMapped:false});
 const mesh=new THREE.Mesh(new THREE.PlaneGeometry(2,2),material);mesh.frustumCulled=false;mesh.renderOrder=-10000;
 mesh.onBeforeRender=(_renderer,_scene,camera)=>{material.uniforms.uProjectionInverse.value.copy(camera.projectionMatrixInverse);material.uniforms.uViewInverse.value.copy(camera.matrixWorld);};
 return mesh;
}
export function createNativeReflectionPass(THREE,{width=1024,height=768,planeY=0}={}){
 const target=new THREE.WebGLRenderTarget(width,height,{format:THREE.RGBAFormat,type:THREE.UnsignedByteType,minFilter:THREE.NearestFilter,magFilter:THREE.NearestFilter,depthBuffer:true,stencilBuffer:false,generateMipmaps:false});
 target.texture.colorSpace=THREE.NoColorSpace;
 const scene=new THREE.Scene(),clones=new Map(),mirror=new THREE.Matrix4().makeScale(1,-1,1);mirror.elements[13]=planeY*2;
 const oldColor=new THREE.Color(),oldViewport=new THREE.Vector4(),oldScissor=new THREE.Vector4();
 return {target,texture:target.texture,resize(w,h){target.setSize(w,h);},render(renderer,objects,camera){
  const used=new Set();for(const object of objects){object.updateWorldMatrix(true,true);object.traverse(source=>{if(!source.isMesh||!source.visible)return;let copy=clones.get(source);if(!copy){copy=new THREE.Mesh(source.geometry,source.material);copy.matrixAutoUpdate=false;copy.frustumCulled=source.frustumCulled;clones.set(source,copy);scene.add(copy);}copy.geometry=source.geometry;copy.material=source.material;copy.visible=true;copy.matrix.copy(mirror).multiply(source.matrixWorld);copy.matrixWorldNeedsUpdate=true;copy.renderOrder=source.renderOrder;used.add(source);});}
  for(const[source,copy]of clones)if(!used.has(source)){scene.remove(copy);clones.delete(source);}
  // WebGL rejects feedback even when a uniform-controlled shader branch does
  // not sample the texture. Unbind the active target from every piece material
  // while rendering its reflection, then restore it for the visible pass.
  const bindings=[];for(const copy of clones.values())for(const material of Array.isArray(copy.material)?copy.material:[copy.material]){if(material?.uniforms?.uReflTexture?.value===target.texture&&!bindings.some(b=>b.material===material)){bindings.push({material,texture:material.uniforms.uReflTexture.value,enabled:material.uniforms.uReflectionsEnabled?.value});material.uniforms.uReflTexture.value=null;if(material.uniforms.uReflectionsEnabled)material.uniforms.uReflectionsEnabled.value=false;material.uniformsNeedUpdate=true;}}
  const oldTarget=renderer.getRenderTarget(),oldAlpha=renderer.getClearAlpha(),oldAutoClear=renderer.autoClear,oldScissorTest=renderer.getScissorTest();renderer.getClearColor(oldColor);renderer.getViewport(oldViewport);renderer.getScissor(oldScissor);
  try{renderer.autoClear=true;renderer.setRenderTarget(target);renderer.setScissorTest(false);renderer.setClearColor(0,0);renderer.clear(true,true,true);renderer.render(scene,camera);}finally{renderer.setRenderTarget(oldTarget);renderer.setClearColor(oldColor,oldAlpha);renderer.setViewport(oldViewport);renderer.setScissor(oldScissor);renderer.setScissorTest(oldScissorTest);renderer.autoClear=oldAutoClear;for(const binding of bindings){binding.material.uniforms.uReflTexture.value=binding.texture;if(binding.material.uniforms.uReflectionsEnabled)binding.material.uniforms.uReflectionsEnabled.value=binding.enabled;binding.material.uniformsNeedUpdate=true;}}
 },dispose(){target.dispose();scene.clear();clones.clear();},limits:['Mirrored-world reflection-pass construction is a reconstruction choice; original native target dimensions/pass order/lighting overrides remain unverified.']};
}
