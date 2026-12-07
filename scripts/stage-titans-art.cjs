// Stage converted visual resources only; never copies the native executable.
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const source=process.argv[2];if(!source)throw Error('Usage: node scripts/stage-titans-art.cjs <converted-assets-directory>');
const input=path.resolve(source),out=path.resolve(__dirname,'../app/chess/assets/titans');
const data=JSON.parse(fs.readFileSync(path.join(input,'portable-geometry.json'),'utf8'));
if(data.source_units_per_square!==5)throw Error('Unexpected model coordinate scale');
fs.mkdirSync(path.join(out,'textures'),{recursive:true});
const manifest={source:'Chess Titans visual resources supplied by the project owner',sourceUnitsPerSquare:5,files:[]};
const record=file=>{const bytes=fs.readFileSync(path.join(out,file));manifest.files.push({file,bytes:bytes.length,sha256:crypto.createHash('sha256').update(bytes).digest('hex')});};
const expected=['pawn','rook','knight','bishop','queen','king','chessboard','chesstable','chesstrim'];
for(const quality of ['high','low']){
 const models=data.models['meshes'+quality];
 for(const name of expected){if(!Array.isArray(models[name])||!models[name].length)throw Error('Missing '+quality+' '+name);for(const part of models[name]){if(part.positions.length!==part.normals.length||part.positions.length/3!==part.uv.length/2||part.indices.length%3||part.indices.some(i=>i<0||i>=part.positions.length/3))throw Error('Invalid '+quality+' '+name);}}
 const file='models-'+quality+'.json';fs.writeFileSync(path.join(out,file),JSON.stringify({source_units_per_square:5,models}));record(file);
}
for(const name of ['boardwood','tablewood','backwood','boardmarble','tablemarble','backmarble','woodlight','wooddark']){const file='textures/'+name+'.png';fs.copyFileSync(path.join(input,'textures',name+'.png'),path.join(out,file));record(file);}
fs.writeFileSync(path.join(out,'manifest.json'),JSON.stringify(manifest,null,2));
console.log('Staged',manifest.files.length,'offline chess art files;',manifest.files.reduce((n,f)=>n+f.bytes,0),'bytes');
