// Workshop and farm tools (Pre-Technical Studies, Agriculture)
module.exports = (h) => { const { P, O, C, E, R, LN, PG, DASH, T, ARR, LB } = h; return [
 { key: 'hammer', title: 'A claw hammer', rx: 'claw hammer|hammer head|parts of a hammer', draw: (L) => ({
   layers: [R(188,100,26,170,8), P('M120,70 L270,70 L270,100 L120,100 Z') + P('M120,70 C90,70 60,90 50,120 C70,110 90,100 120,100 Z'), PG('270,70 296,76 296,94 270,100', '#fff')],
   labels: [LB(200,180,290,170,L('Handle (shaft)'),'r'), LB(190,84,110,30,L('Head'),'r'), LB(70,104,10,150,L('Claw'),'r'), LB(290,84,340,50,L('Striking face'),'r')].map((x) => x) }) },
 { key: 'saw', title: 'A hand saw', rx: 'hand saw|tenon saw|rip saw|crosscut saw|saw teeth|saw blade', draw: (L) => ({
   layers: [PG('90,100 340,100 340,180 90,150', '#fff') + O('M90,150 L340,180', 0) , [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15].map((i) => PG(`${90 + i * 15.6},${150 + i * 1.9} ${97 + i * 15.6},${164 + i * 1.9} ${105 + i * 15.6},${151 + i * 1.9}`,'#fff',1.5)).join(''),
     P('M60,60 C60,40 120,40 130,60 L130,140 C130,150 60,160 60,130 Z') + C(96,96,12,'#fff')],
   labels: [LB(96,96,30,30,L('Handle'),'r'), LB(220,120,260,40,L('Blade'),'r'), LB(230,166,300,230,L('Teeth'),'r'), LB(340,140,340,230,L('Toe'),'l'.replace('l','r'))].map((x) => x) }) },
 { key: 'try_square', title: 'A try square', rx: 'try square|square for marking|mark a right angle|marking out', draw: (L) => ({
   layers: [R(60,50,40,200,0) + R(100,50,200,30,0), [0,1,2,3,4,5,6,7,8,9].map((i) => LN(100 + i * 20,80,100 + i * 20,i % 2 ? 90 : 96,2)).join(''), R(66,60,28,0,0) + LN(100,80,100,250,0)],
   labels: [LB(80,150,10,150,L('Stock (handle)'),'r'), LB(200,66,200,16,L('Blade'),'r'), LB(180,88,260,120,L('Scale'),'r'), LB(100,80,140,276,L('Right angle (90°)'),'r')].map((x) => x) }) },
 { key: 'screwdriver_spanner', title: 'Screwdriver and spanner', rx: 'screwdriver|spanner|wrench|pliers|chisel|hand drill|tool for tightening', draw: (L) => ({
   layers: [R(40,70,100,40,18) + [0,1,2,3,4].map((i) => LN(56 + i * 16,74,56 + i * 16,106,2)).join(''), R(140,86,130,8,0) + PG('270,82 310,82 310,98 270,98', '#fff'), R(60,190,150,28,10) + C(250,204,36) + R(250,190,50,28,0,'#fff',0) + LN(250,190,290,190,3) + LN(250,218,290,218,3) + C(100,204,8,'#fff',2)],
   labels: [LB(90,90,20,30,L('Handle (grip)'),'r'), LB(200,90,200,30,L('Shaft'),'r'), LB(300,90,340,60,L('Tip'),'r'), LB(275,204,340,150,L('Jaw (opening)'),'r'), LB(130,204,60,270,L('Handle of spanner'),'r')] }) },
 { key: 'jembe', title: 'A hoe (jembe) and a panga', rx: 'jembe|hoe|panga|machete|rake|garden fork|spade|shovel|farm tools', draw: (L) => ({
   layers: [O('M60,40 L190,226', 9) + PG('176,214 250,196 270,236 196,250', '#fff'), R(290,40,18,140,6) + P('M308,70 L380,70 C390,100 370,150 330,176 L308,176 Z', '#fff') + LN(310,74,376,74,1.5)],
   labels: [LB(120,130,20,60,L('Wooden handle'),'r'), LB(230,230,260,280,L('Metal blade (hoe)'),'r'), LB(299,110,330,24,L('Handle'),'r'), LB(350,120,380,190,L('Blade (panga)'),'l')] }) },
 { key: 'wheelbarrow', title: 'A wheelbarrow', rx: 'wheelbarrow|barrow|load carrier|trolley', draw: (L) => ({
   layers: [C(90,220,36) + C(90,220,8) , PG('120,120 300,120 270,200 150,200', '#fff'), O('M150,200 L90,220 M300,150 L370,110 M270,200 L370,112 M270,200 L270,260 M150,200 L150,260', 6)],
   labels: [LB(90,220,10,270,L('Wheel'),'r'), LB(200,140,200,60,L('Tray (container)'),'r'), LB(340,120,350,60,L('Handle'),'r'), LB(270,250,300,280,L('Leg'),'r')] }) },
]; };
