// Original, offline SVG diagrams for reviewed lesson contexts; no stock photos.
const fs=require('fs'),path=require('path'),sharp=require('E:/JifunzeHub/tools/svgr/node_modules/sharp');
const root=path.resolve(__dirname,'..'),source=path.join(root,'art/diagrams/context');fs.mkdirSync(source,{recursive:true});
const esc=s=>String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;');
const text=(x,y,t,size=24,anchor='start')=>`<text x="${x}" y="${y}" font-size="${size}" text-anchor="${anchor}" fill="#273a50" font-family="Arial,sans-serif">${esc(t)}</text>`;
const line=(x,y,u,v,c='#344459',w=3)=>`<path d="M${x} ${y} L${u} ${v}" fill="none" stroke="${c}" stroke-width="${w}"/>`;
const rect=(x,y,w,h,c,rx=8)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${rx}" fill="${c}" stroke="#344459" stroke-width="3"/>`;
const circle=(x,y,r,c)=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${c}" stroke="#344459" stroke-width="3"/>`;
const arrow=(x,y,u,v)=>`<path d="M${x} ${y} L${u} ${v}" fill="none" stroke="#344459" stroke-width="3" marker-end="url(#tip)"/>`;
const svg=(title,body)=>`<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="747" viewBox="0 0 900 560"><title>${esc(title)}</title><defs><marker id="tip" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10Z" fill="#344459"/></marker></defs><rect width="900" height="560" fill="white"/>${text(450,45,title,29,'middle')}${body}</svg>`;
const assets={};
assets.x_review_integrated_farm=svg('Integrated farming: reusing resources',`
 ${rect(50,130,220,155,'#f9e3c5')}${text(160,164,'Livestock',24,'middle')}
 ${rect(340,130,220,155,'#eee2cf')}${text(450,164,'Compost',24,'middle')}
 ${rect(630,130,220,155,'#e0f0d4')}${text(740,164,'Crops',24,'middle')}
 ${rect(330,350,240,145,'#d9f0fc')}${text(450,384,'Fish pond',24,'middle')}
 ${rect(95,204,105,42,'#b58a67')}${circle(211,215,20,'#b58a67')}${line(106,246,106,269)}${line(188,246,188,269)}
 <path d="M390 256 Q414 200 440 231 Q465 194 512 256Z" fill="#8f714e"/>
 ${[680,740,800].map(x=>`<path d="M${x} 261 V208 M${x} 235 Q${x-27} 213 ${x-27} 201 Q${x} 206 ${x} 235 M${x} 226 Q${x+27} 204 ${x+27} 194 Q${x} 199 ${x} 226" fill="#5e9e4c" stroke="#344459" stroke-width="2"/>`).join('')}
 <ellipse cx="450" cy="445" rx="90" ry="31" fill="#8dc9e9"/>
 <path d="M414 442 Q440 420 468 442 Q440 462 414 442 L401 428 V455Z" fill="#e7aa65" stroke="#344459" stroke-width="2"/>
 ${arrow(270,215,340,215)}${text(305,199,'Waste',20,'middle')}${arrow(560,215,630,215)}${text(595,199,'Manure',20,'middle')}
 <path d="M740 130 V96 H160 V130" fill="none" stroke="#344459" stroke-width="3" marker-end="url(#tip)"/>${text(450,85,'Crop residues for feed',22,'middle')}
 <path d="M570 430 H740 V285" fill="none" stroke="#344459" stroke-width="3" marker-end="url(#tip)"/>${text(695,455,'Water for crops',22,'middle')}
 ${text(450,538,'Arrows show resources moving between farm enterprises.',21,'middle')}`);
assets.x_review_hay_bale=svg('Baled hay',`
 <path d="M240 190 L335 135 H665 L570 190Z" fill="#f4d178" stroke="#755b34" stroke-width="4"/>
 <path d="M570 190 L665 135 V365 L570 420Z" fill="#c8a457" stroke="#755b34" stroke-width="4"/>
 ${rect(240,190,330,230,'#e1be66',0)}
 ${Array.from({length:13},(_,i)=>line(255,206+i*15,554,210+i*15,'#b49448',2)).join('')}
 <path d="M330 420 V190 L425 135 M470 420 V190 L565 135" fill="none" stroke="#765a37" stroke-width="9"/>
 ${text(90,270,'Dry forage',24)}${arrow(205,277,282,295)}${text(692,230,'Twine',24)}${arrow(686,242,529,156)}
 ${text(450,510,'Dry forage is compressed and tied into a compact bale.',22,'middle')}`);
assets.x_review_wind_erosion=svg('Wind erosion',`
 <path d="M100 340 Q400 300 800 340 V455 H100Z" fill="#cda76d" stroke="#755b34" stroke-width="3"/>
 <path d="M100 340 Q400 300 800 340" fill="none" stroke="#765a37" stroke-width="14"/>
 ${[0,1,2].map(i=>`<path d="M120 ${145+i*48} Q300 ${120+i*48} 485 ${145+i*48} T770 ${145+i*48}" fill="none" stroke="#76a6bd" stroke-width="5" marker-end="url(#tip)"/>`).join('')}
 ${[[430,298],[470,274],[535,248],[598,235],[666,254],[730,221],[520,299],[630,280],[760,270]].map(([x,y])=>circle(x,y,5,'#a67e45')).join('')}
 ${text(105,106,'Wind',24)}${text(90,499,'Exposed topsoil',23)}${arrow(293,487,320,331)}
 ${text(565,472,'Soil particles carried away',22)}${arrow(685,443,630,280)}
 ${text(450,540,'Wind can remove loose, exposed topsoil.',22,'middle')}`);
assets.x_review_water_treading=svg('Treading water: staying upright',`
 <path d="M230 190 Q270 180 310 190 T390 190 T470 190 T550 190 T630 190 T710 190 V500 H230Z" fill="#d9f0fc"/>
 ${circle(450,133,35,'#e9b790')}<path d="M420 123 Q450 83 480 123" fill="#40372f"/>
 <path d="M436 169 L436 189 L464 189 L464 169 M424 198 Q450 184 476 198 L481 310 L419 310Z" fill="#e9b790" stroke="#344459" stroke-width="3"/>
 <path d="M424 205 L380 232 L336 211 M476 205 L520 232 L564 211" fill="none" stroke="#344459" stroke-width="16" stroke-linecap="round"/>
 <path d="M438 310 L410 363 L389 405 M462 310 L491 363 L515 405" fill="none" stroke="#344459" stroke-width="17" stroke-linecap="round"/>
 <path d="M311 240 Q335 270 360 239 M540 239 Q565 270 589 240 M365 394 Q365 435 414 435 Q445 422 414 401 M484 401 Q455 422 488 435 Q536 435 536 394" fill="none" stroke="#2377ae" stroke-width="4" marker-end="url(#tip)"/>
 ${text(40,121,'Head above water',23)}${arrow(250,129,431,140)}
 ${text(610,270,'Arms scull',23)}${text(610,300,'near the surface',23)}${arrow(603,258,549,219)}
 ${text(40,365,'Legs keep moving',23)}${text(40,395,'underwater',23)}${arrow(250,377,401,380)}
 ${text(450,535,'Practise with a qualified teacher or lifeguard. Never practise alone.',20,'middle')}`);
const male=[2,5,8,10,12,13],female=[3,6,8,10,11,12],ages=['75+','60–74','45–59','30–44','15–29','0–14'];
if(male.reduce((a,b)=>a+b,0)+female.reduce((a,b)=>a+b,0)!==100)throw Error('Pyramid percentages must total 100');
let pyramid=text(260,95,'Male',24,'middle')+text(630,95,'Female',24,'middle');
ages.forEach((age,i)=>{const y=120+43*i;pyramid+=rect(395-male[i]*20,y,male[i]*20,29,'#88bbed',0)+rect(505,y,female[i]*20,29,'#e7b7dc',0)+text(450,y+22,age,22,'middle')});
for(const v of [0,5,10,15]){pyramid+=text(395-v*20,422,v+'%',20,'middle')+text(505+v*20,422,v+'%',20,'middle')}
assets.x_review_population_pyramid=svg('Age-sex pyramid',pyramid+text(450,463,'Age groups: youngest at the bottom',22,'middle')+text(450,502,'Bar length shows each group’s share of the whole population.',21,'middle')+text(450,536,'Illustrative data — male and female percentages together total 100%.',20,'middle'));
assets.x_review_teamwork=svg('Working together',`
 ${rect(365,262,175,145,'#e5bc7b')}${line(452,262,452,407)}${rect(431,262,40,70,'#b48750',0)}
 ${circle(260,155,42,'#b57a50')}${circle(645,155,42,'#825637')}
 <path d="M215 211 L304 211 L316 351 L210 351Z" fill="#2d7aaf" stroke="#344459" stroke-width="4"/><path d="M600 211 L687 211 L697 351 L591 351Z" fill="#45856a" stroke="#344459" stroke-width="4"/>
 <path d="M290 235 L340 298 L365 315 M616 235 L575 298 L540 315" fill="none" stroke="#344459" stroke-width="22" stroke-linecap="round"/>
 <path d="M235 351 L220 470 M286 351 L305 470 M616 351 L600 470 M670 351 L690 470" fill="none" stroke="#344459" stroke-width="24" stroke-linecap="round"/>
 ${line(125,490,775,490,'#7b8794',4)}${text(450,535,'Share roles, communicate clearly and follow safe handling rules.',22,'middle')}`);
assets.x_review_garden_sprayer=svg('A garden sprayer',`
 ${rect(295,220,290,255,'#d6e5b7',35)}${rect(360,168,155,60,'#526a80',8)}${rect(380,130,115,38,'#526a80',5)}
 <path d="M430 130 V88 H490 M510 188 H650 L710 217" fill="none" stroke="#344459" stroke-width="16" stroke-linecap="round"/>
 ${rect(332,300,215,84,'white',4)}${text(440,352,'SPRAYER',25,'middle')}
 ${circle(742,238,6,'#8bc7e8')}${circle(766,248,6,'#8bc7e8')}${circle(749,265,6,'#8bc7e8')}
 ${text(450,530,'Use only labelled products and follow the teacher’s safety instructions.',20,'middle')}`);
let ply='';for(let i=0;i<5;i++){const y=155+i*58;ply+=rect(170,y,560,58,i%2?'#eacb94':'#b98b55',0);if(i%2)for(let x=200;x<720;x+=45)ply+=line(x,y+8,x,y+48,'#a27c4c',2);else for(let j=15;j<50;j+=14)ply+=line(188,y+j,710,y+j,'#88613e',2);}
assets.x_plywood=svg('Plywood: layers of wood veneer',ply+text(450,505,'Adjacent layers have their grain running in different directions.',22,'middle')+text(450,540,'The veneers are bonded with adhesive.',21,'middle'));
assets.x_fruitbasket=svg('A basket of fruit',`
 <path d="M220 275 Q450 230 680 275 L630 466 Q450 510 270 466Z" fill="#d8a85d" stroke="#6f532e" stroke-width="5"/>
 <path d="M260 270 Q260 80 450 90 Q640 80 640 270" fill="none" stroke="#6f532e" stroke-width="22"/>
 ${circle(330,248,62,'#e75c4d')}${circle(475,256,66,'#f5ac42')}${circle(575,251,52,'#7eae57')}
 <path d="M357 213 Q418 83 535 172 Q446 147 407 250Z" fill="#f2d34f" stroke="#9c8437" stroke-width="3"/>
 ${[0,1,2,3,4,5].map((_,i)=>circle(570+(i%2)*25,287+Math.floor(i/2)*26,21,'#8065a4')).join('')}
 <path d="M220 300 Q450 345 680 300 M265 367 Q450 408 653 367 M270 425 Q450 463 640 425" fill="none" stroke="#8d6838" stroke-width="8"/>`);
(async()=>{for(const [name,xml]of Object.entries(assets)){fs.writeFileSync(path.join(source,name+'.svg'),xml);const target=path.join(root,'art/web/cut',name+'.png'),temp=target+'.new';fs.writeFileSync(temp,await sharp(Buffer.from(xml)).png().toBuffer());fs.renameSync(temp,target);}console.log('Built',Object.keys(assets).length,'reviewed context diagrams');})().catch(e=>{console.error(e);process.exitCode=1});
