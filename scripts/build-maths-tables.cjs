const fs=require('fs'),path=require('path'),core=require('../app/maths-tool-core.js');
const names={squares:'Squares',roots:'Square roots',cubes:'Cubes',cubeRoots:'Cube roots',reciprocals:'Reciprocals',logs:'Common logarithms',sine:'Sine',cosine:'Cosine',tangent:'Tangent'};
const data={version:1,precision:4,note:'Generated four-figure practice tables. Mean differences are approximate interpolation corrections, in units of the last displayed decimal place. Recalculate the decimal point using the original magnitude.',tables:{}};
for(const [kind,title]of Object.entries(names)){
 const angle=['sine','cosine','tangent'].includes(kind),f=core.functions[kind],rows=[];
 const bases=angle?Array.from({length:90},(_,i)=>[i,.1]):[...Array.from({length:90},(_,i)=>[(i+10)/10,.01]),...(['roots','cubeRoots'].includes(kind)?Array.from({length:90},(_,i)=>[i+10,.1]):[]),...(kind==='cubeRoots'?Array.from({length:90},(_,i)=>[100+i*10,1]):[])];
 for(const [base,step]of bases){
  const middle=f(base+step*4.5),decimals=['logs','sine','cosine'].includes(kind)?4:Math.max(0,3-Math.floor(Math.log10(Math.abs(middle)||1)));
  const values=Array.from({length:10},(_,c)=>{const v=f(base+c*step);return Number.isFinite(v)?(['logs','sine','cosine'].includes(kind)?v.toFixed(4):v.toPrecision(4)):'—'});
  const md=Array.from({length:angle?5:9},(_,d)=>Math.round((f(base+step*9)-f(base))/(angle?9*6:9*10)*(d+1)*10**decimals));
  rows.push({row:angle||base>=10?String(base):base.toFixed(1),inputStep:step,values,meanDifferences:md,decimalPlaces:decimals});
 }
 if(angle)rows.push({row:'90',values:[kind==='tangent'?'—':f(90).toFixed(4),...Array(9).fill('—')],meanDifferences:Array(5).fill('—'),decimalPlaces:4});
 data.tables[kind]={title,angle,meanDifferenceColumns:Array.from({length:angle?5:9},(_,i)=>'MD '+(i+1)+(angle?'′':'')),columns:angle?['0′','6′','12′','18′','24′','30′','36′','42′','48′','54′']:Array.from({length:10},(_,i)=>String(i)),rows};
}
fs.writeFileSync(path.join(__dirname,'../app/maths-tables.json'),JSON.stringify(data));console.log('Generated 9 mathematical tables, '+Object.values(data.tables).reduce((n,t)=>n+t.rows.length,0)+' rows');
