// Pure numerical engine shared by the drawer and automated verification.
(function(global){
'use strict';
const functions={squares:x=>x*x,roots:Math.sqrt,cubes:x=>x*x*x,cubeRoots:Math.cbrt,reciprocals:x=>1/x,logs:Math.log10,sine:x=>Math.sin(x*Math.PI/180),cosine:x=>Math.cos(x*Math.PI/180),tangent:x=>Math.abs(x-90)<1e-10?NaN:Math.tan(x*Math.PI/180)};
const four=x=>Number.isFinite(x)?Number(x.toPrecision(4)):null;
const tableValue=(kind,x)=>{const v=functions[kind](x);return Number.isFinite(v)?(['logs','sine','cosine'].includes(kind)?Number(v.toFixed(4)):four(v)):null;};
function normalize(kind,n){if(!Number.isFinite(n)||n<=0)throw Error('Enter a positive number');const stride=kind==='roots'?2:kind==='cubeRoots'?3:1,exponent=Math.floor(Math.log10(n)/stride)*stride;return {mantissa:n/10**exponent,exponent};}
function reference(kind,row,column=0){const angle=['sine','cosine','tangent'].includes(kind),step=angle?.1:['roots','cubeRoots'].includes(kind)&&Number(row)>=10?(Number(row)>=100?1:.1):.01,x=Number(row)+Number(column)*step,max=kind==='roots'?100:kind==='cubeRoots'?1000:10;if(!functions[kind]||!Number.isFinite(x)||x<0||angle&&x>90||!angle&&(x<1||x>=max))throw Error('Outside the table range');return {input:x,exact:functions[kind](x),value:tableValue(kind,x)};}
// A small parser: no eval, Function, executable properties or implicit JS syntax.
function calculate(expression,mode='DEG',variables={},trace={}){
 const text=String(expression).trim().replace(/×/g,'*').replace(/[÷]/g,'/').replace(/−/g,'-').replace(/(\d+(?:\.\d+)?)°(?:(\d+(?:\.\d+)?)[′'])?(?:(\d+(?:\.\d+)?)[″"])?/g,(_,d,m,s)=>String(Number(d)+Number(m||0)/60+Number(s||0)/3600));
 if(text.length>500)throw Error('Expression is too long');
 const re=/\s*(?:(\d*\.?\d+(?:e[+-]?\d+)?)|([a-z]+)|([+\-*/^()!,]))/igy,tokens=[];let cursor=0;
 while(cursor<text.length){re.lastIndex=cursor;const m=re.exec(text);if(!m)throw Error('Check the expression');tokens.push(m[1]!==undefined?{type:'number',value:Number(m[1])}:{type:m[2]?'name':m[3],value:m[2]||m[3]});cursor=re.lastIndex;}
 let at=0,depth=0;const angle=x=>mode==='DEG'?x*Math.PI/180:mode==='GRA'?x*Math.PI/200:x,from=x=>mode==='DEG'?x*180/Math.PI:mode==='GRA'?x*200/Math.PI:x;
 const factorial=n=>{if(!Number.isInteger(n)||n<0||n>170)throw Error('Factorial requires an integer from 0 to 170');let v=1;for(let i=2;i<=n;i++)v*=i;return v;};
 const combination=(n,r,permutation=false)=>{if(!Number.isInteger(n)||!Number.isInteger(r)||n<0||r<0||r>n||n>170)throw Error('Use whole numbers with 0 ≤ r ≤ n ≤ 170');let v=1;for(let i=0;i<r;i++)v*=permutation?n-i:(n-i)/(i+1);return Math.round(v);};
 const fn={sqrt:Math.sqrt,cbrt:Math.cbrt,root:(n,x)=>{if(n===0)return NaN;return x<0&&Number.isInteger(n)&&Math.abs(n%2)===1?-Math.pow(-x,1/n):Math.pow(x,1/n)},log:Math.log10,ln:Math.log,abs:Math.abs,fact:factorial,ncr:(n,r)=>combination(n,r),npr:(n,r)=>combination(n,r,true),pol:(x,y)=>{trace.coordinates={r:Math.hypot(x,y),angle:from(Math.atan2(y,x))};return trace.coordinates.r},rect:(r,a)=>{trace.coordinates={x:r*Math.cos(angle(a)),y:r*Math.sin(angle(a))};return trace.coordinates.x},sinh:Math.sinh,cosh:Math.cosh,tanh:Math.tanh,asinh:Math.asinh,acosh:Math.acosh,atanh:Math.atanh,sin:x=>Math.sin(angle(x)),cos:x=>Math.cos(angle(x)),tan:x=>Math.abs(Math.cos(angle(x)))<1e-12?NaN:Math.tan(angle(x)),asin:x=>from(Math.asin(x)),acos:x=>from(Math.acos(x)),atan:x=>from(Math.atan(x))};
 const take=type=>{if(tokens[at]?.type===type){at++;return true}return false};
 function primary(){if(++depth>60)throw Error('Too many brackets');let v;const t=tokens[at++];if(!t)throw Error('Complete the expression');
  if(t.type==='number')v=t.value;
  else if(t.type==='('){v=sum();if(!take(')'))throw Error('Close the bracket');}
  else if(t.type==='name'&&['pi','e'].includes(t.value))v=t.value==='pi'?Math.PI:Math.E;
  else if(t.type==='name'&&Object.hasOwn(variables,t.value)&&Number.isFinite(variables[t.value]))v=variables[t.value];
  else if(t.type==='name'&&fn[t.value]){if(!take('('))throw Error('Use brackets after a function');const args=[sum()];while(take(','))args.push(sum());if(!take(')'))throw Error('Close the function bracket');const count=['root','ncr','npr','pol','rect'].includes(t.value)?2:1;if(args.length!==count)throw Error('Check the number of function arguments');v=fn[t.value](...args);}
  else throw Error('Check the expression');
  depth--;return v;
 }
 function power(){const v=primary();return take('^')?v**unary():v;}
 function unary(){if(take('+'))return unary();if(take('-'))return -unary();return power();}
 function product(){let v=unary();while(['*','/'].includes(tokens[at]?.type)){const op=tokens[at++].type,b=unary();if(op==='/'&&b===0)throw Error('Cannot divide by zero');v=op==='*'?v*b:v/b;}return v;}
 function sum(){let v=product();while(['+','-'].includes(tokens[at]?.type)){const op=tokens[at++].type,b=product();v=op==='+'?v+b:v-b;}return v;}
 if(!tokens.length)return 0;const result=sum();if(at!==tokens.length)throw Error('Check the operators');if(!Number.isFinite(result))throw Error('Outside the real-number range');return result;
}
function allowed(question){
 const explicit=question?.allowedTools;if(explicit!==undefined){if(explicit==='both')return ['tables','calculator'];if(explicit==='none')return [];if(Array.isArray(explicit))return explicit.filter(x=>['tables','calculator','instruments'].includes(x));return ['tables','calculator','instruments'].includes(explicit)?[explicit]:[];}
 const text=String(question?.q||question?.text||question?.prompt||'').replace(/<[^>]*>/g,' ');
 if(/without (?:a )?(?:scientific )?calculator|mental(?:ly| maths)?|long multiplication|non.calculator/i.test(text))return [];
 if(/use (?:the )?(?:(?:mathematical|four.figure) )?tables|using (?:the )?tables|from (?:the )?tables/i.test(text)||question?.tableRef)return ['tables'];
 if(/(?:use|using|with) (?:a |the )?(?:scientific )?calculator/i.test(text))return ['calculator'];
 if(/(?:use|using) (?:a |the )?(?:ruler|protractor|compass|set square)|(?:draw|construct|measure).{0,60}with (?:a |the )?(?:ruler|protractor|compass)/i.test(text))return ['instruments'];
 // Undeclared assessment questions default to no external aids. Lessons allow
 // all three. Authors can explicitly opt in with allowedTools.
 return question?[]:['tables','calculator','instruments'];
}
const api={functions,four,tableValue,normalize,reference,calculate,allowed};global.ictlMathCore=api;if(typeof module!=='undefined')module.exports=api;
})(typeof window==='undefined'?globalThis:window);
