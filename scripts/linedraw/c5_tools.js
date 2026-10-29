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
 { key: 'screwdriver_spanner', title: 'Screwdriver and spanner', rx: 'screwdriver|spanner|wrench|pliers|chisel|hand drill|plane tool|tool for tightening', draw: (L) => ({
   layers: [R(50,80,90,30,14) + R(140,90,120,10,0) + PG('260,90 290,94 290,96 260,100', '#fff'), P('M70,190 L240,190 C260,170 300,170 310,200 C320,230 290,250 260,230 L240,230 L70,230 Z', '#fff') + C(120,210,10,'#fff'), PG('90,160 106,150 118,160 98,170', '#fff', 0)],
   labels: [LB(95,95,20,40,L('Handle'),'r'), LB(200,95,200,50,L('Shaft'),'r'), LB(290,95,340,70,L('Tip'),'r'), LB(300,210,340,260,L('Jaw (opening)'),'r'), LB(120,212,60,270,L('Handle of spanner'),'r')].map((x) => x) }) },
 { key: 'jembe', title: 'A hoe (jembe) and a panga', rx: 'jembe|hoe|panga|machete|rake|garden fork|spade|shovel|farm tools', draw: (L) => ({
   layers: [O('M80,50 L200,250', 8) + PG('180,240 240,240 230,270 190,270', '#fff'), O('M300,50 L300,250', 8) + P('M306,130 C340,150 370,200 330,240 L306,230 Z', '#fff')],
   labels: [LB(120,100,30,60,L('Wooden handle'),'r'), LB(210,256,260,282,L('Metal blade'),'r'), LB(300,100,340,40,L('Handle'),'r'), LB(340,200,380,150,L('Blade (panga)'),'l'.replace('l','r'))].map((x) => x) }) },
 { key: 'wheelbarrow', title: 'A wheelbarrow', rx: 'wheelbarrow|barrow|load carrier|trolley', draw: (L) => ({
   layers: [C(90,220,36) + C(90,220,8) , PG('120,120 300,120 270,200 150,200', '#fff'), O('M150,200 L90,220 M300,150 L370,110 M270,200 L370,112 M270,200 L270,260 M150,200 L150,260', 6)],
   labels: [LB(90,220,10,270,L('Wheel'),'r'), LB(200,140,200,60,L('Tray (container)'),'r'), LB(340,120,350,60,L('Handle'),'l'.replace('l','r')), LB(270,250,300,280,L('Leg'),'r')].map((x) => x) }) },
]; };
