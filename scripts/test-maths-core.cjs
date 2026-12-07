const assert=require('node:assert/strict'),core=require('../app/maths-tool-core.js'),data=require('../app/maths-tables.json');
let checks=0;const near=(got,want,tolerance=1e-10)=>{assert.ok(Math.abs(got-want)<tolerance,`${got} != ${want}`);checks++};
for(const [expression,value]of [['4.27^3',77.854483],['2+3*4',14],['(2+3)*4',20],['-3^2',-9],['(-3)^2',9],['2^3^2',512],['2^-3',.125],['sqrt(81)',9],['cbrt(-27)',-3],['log(1000)',3],['sin(30)',.5],['cos(60)',.5],['tan(45)',1],['asin(0.5)',30],['acos(0.5)',60],['atan(1)',45],['(1+2)/(4+5)',1/3],['1e-3*1000',1],[' 4 + 2 ',6]])near(core.calculate(expression),value);
near(core.calculate('sin(pi/2)','RAD'),1);
for(const expression of ['1/0','sqrt(-1)','log(0)','tan(90)','asin(2)','1;alert(1)','process.exit()','2(3)','2+','2..3']){assert.throws(()=>core.calculate(expression));checks++}
assert.deepEqual(core.allowed({allowedTools:'none'}),[]);assert.deepEqual(core.allowed({allowedTools:'both'}),['tables','calculator']);assert.deepEqual(core.allowed({q:'Use tables to find the cube.'}),['tables']);assert.deepEqual(core.allowed({q:'Find this mentally.'}),[]);assert.deepEqual(core.allowed({allowedTools:['instruments']}),['instruments']);checks+=5;
for(const [kind,t]of Object.entries(data.tables))for(const row of t.rows)row.values.forEach((value,column)=>{if(value==='—')return;const input=Number(row.row)+column*(row.inputStep||(t.angle?.1:.01));near(Number(value),core.tableValue(kind,input),1e-9)});
near(core.reference('roots',42,7).value,6.535);near(core.reference('cubeRoots',427,0).value,7.53);near(core.normalize('roots',4270).mantissa,42.7);near(core.normalize('cubeRoots',.427).mantissa,427);near(core.calculate('ncr(5,3)'),10);near(core.calculate('fact(5)'),120);near(core.calculate('root(3,-27)'),-3);near(core.calculate('63°52′41″'),63+52/60+41/3600);near(core.calculate('A+2','DEG',{A:7}),9);
// Numeric equality alone misses repeated ranges: verify the printed input
// intervals meet exactly and every lookup belongs to one row.
const cubeRows=data.tables.cubeRoots.rows,large=cubeRows.filter(r=>Number(r.row)>=100);
assert.equal(large.length,90);assert.equal(cubeRows.length,270);checks+=2;
for(let i=1;i<cubeRows.length;i++){const previous=cubeRows[i-1];near(Number(cubeRows[i].row),Number(previous.row)+10*previous.inputStep);}
for(const input of [100,109,110,249,250,259,990,999]){const matches=cubeRows.filter(r=>input>=Number(r.row)&&input<Number(r.row)+r.inputStep*10);assert.equal(matches.length,1,'Repeated lookup '+input);checks++;}
const report={status:'PASS',checks,tables:Object.keys(data.tables).length};const fs=require('node:fs'),path=require('node:path'),out=path.join(__dirname,'../test_screenshots/maths-tools');fs.mkdirSync(out,{recursive:true});fs.writeFileSync(path.join(out,'numerical-result.json'),JSON.stringify(report,null,2));console.log(JSON.stringify(report));
