// Plain drawings of buildings and objects of worship (Religious Education), and a few common objects
module.exports = (h) => { const { P, O, C, E, R, LN, PG, DASH, T, ARR, LB } = h; return [
 { key: 'church', title: 'A church building', rx: 'parts of a church|church building|altar|steeple|pulpit', draw: (L) => ({
   layers: [R(100,130,200,120,0) + PG('90,130 200,70 310,130','#fff'), R(170,184,60,66,0) + R(116,160,36,40,0) + R(248,160,36,40,0), R(186,20,28,60,0) + LN(200,0,200,28,0) + LN(188,30,212,30,3) + LN(200,14,200,50,3)],
   labels: [LB(200,50,300,20,L('Cross on the steeple'),'r'), LB(250,100,320,90,L('Roof'),'r'), LB(200,220,320,230,L('Main door'),'r'), LB(134,180,30,200,L('Window'),'r')].map((x) => x) }) },
 { key: 'mosque', title: 'A mosque', rx: 'parts of a mosque|minaret|mihrab|dome of the mosque|prayer hall', draw: (L) => ({
   layers: [R(110,150,180,100,0) + O('M130,150 C130,80 270,80 270,150', 3), R(300,60,26,190,0) + PG('296,60 313,24 330,60','#fff'), R(180,186,40,64,20) + R(130,176,26,34,12) + R(244,176,26,34,12) + C(313,10,0) + O('M200,70 L200,50 M190,56 Q200,40 210,56',2)],
   labels: [LB(200,86,60,30,L('Dome'),'r'), LB(313,40,350,14,L('Minaret'),'r'), LB(200,220,300,282,L('Entrance'),'r'), LB(143,192,30,230,L('Window'),'r')].map((x) => x) }) },
 { key: 'quran_stand', title: 'A Quran stand (rehal) and Quran', rx: 'rehal|quran stand', draw: (L) => ({
   layers: [PG('140,90 210,60 280,90 210,120', '#fff') + O('M210,60 L210,120', 2), O('M140,90 L140,200 M280,90 L280,200 M140,200 L210,230 L280,200 M210,120 L210,230', 4) + O('M150,160 L270,160', 0), PG('160,104 210,82 260,104 210,126','#fff',0)],
   labels: [LB(180,90,60,40,L('Open Quran'),'r'), LB(140,150,40,200,L('Stand (rehal)'),'r'), LB(250,214,300,262,L('Legs (crossed)'),'r')].map((x) => x) }) },
 { key: 'bible', title: 'The Bible', rx: 'parts of the bible|structure of the bible|books of the bible|old testament and (the )?new testament', draw: (L) => ({
   layers: [R(110,50,180,200,6) + R(122,50,0,200,0), LN(130,50,130,250,3) + LN(110,70,290,70,2) + LN(110,230,290,230,2), LN(200,100,200,160,5) + LN(176,126,224,126,5)],
   labels: [LB(200,126,300,40,L('Cross on the cover'),'r'), LB(130,150,30,200,L('Spine'),'r'), LB(250,230,310,262,L('Cover'),'r')].map((x) => x) }) },
 { key: 'cross', title: 'The cross', rx: 'the cross of jesus|crucifix|calvary|golgotha|symbol of the cross', draw: (L) => ({
   layers: [R(184,30,32,230,0) + R(120,90,160,32,0), O('M200,30 L200,260 M120,106 L280,106', 0)],
   labels: [LB(200,50,300,30,L('Upright beam'),'r'), LB(130,106,40,60,L('Cross beam'),'r'), LB(200,230,300,250,L('Hill of Calvary (Golgotha)'),'r')].map((x) => x) }) },
 { key: 'diya', title: 'A diya (oil lamp)', rx: 'diya|oil lamp|deepavali|diwali|festival of lights', draw: (L) => ({
   layers: [P('M80,170 C80,230 320,230 320,170 C300,190 100,190 80,170 Z') + O('M80,170 C120,150 280,150 320,170', 3), P('M120,150 C150,130 250,130 280,150 L240,150 Z', '#fff', 2) + LN(200,150,200,126,4), P('M200,126 C176,96 196,76 200,46 C212,76 228,96 200,126 Z') + P('M200,122 C190,106 198,96 200,86 C206,98 212,108 200,122 Z', '#fff', 2)],
   labels: [LB(200,60,300,30,L('Flame'),'r'), LB(200,128,300,100,L('Wick'),'r'), LB(160,180,40,230,L('Oil'),'r'), LB(300,190,330,250,L('Clay bowl'),'r')].map((x) => x) }) },
 { key: 'mandir', title: 'A Hindu temple (mandir)', rx: 'mandir|hindu temple|shikhara|garbha griha|parts of a (hindu )?temple', draw: (L) => ({
   layers: [R(90,170,220,80,0) + R(140,196,50,54,0) + R(210,196,50,54,0), PG('110,170 200,50 290,170', '#fff') + PG('150,170 200,98 250,170', '#fff', 2), LN(200,50,200,20,4) + PG('200,20 220,28 200,36', '#000', 1) + LN(120,170,280,170,0) + [0,1,2,3].map((i) => LN(120 + i * 54,190,120 + i * 54,170,2)).join('')],
   labels: [LB(200,30,300,16,L('Flag (dhwaja)'),'r'), LB(200,110,300,90,L('Spire (shikhara)'),'r'), LB(165,225,30,260,L('Entrance'),'r'), LB(235,225,300,268,L('Shrine (garbha griha)'),'r')].map((x) => x) }) },
 { key: 'tasbih', title: 'Prayer beads (tasbih)', rx: 'tasbih|prayer beads|rosary|beads of prayer|japa mala|mala', draw: (L) => ({
   layers: [[...Array(24).keys()].map((i) => C(200 + 90 * Math.cos(i * Math.PI / 12 - Math.PI / 2),130 + 90 * Math.sin(i * Math.PI / 12 - Math.PI / 2),8)).join(''), C(200,40,12) + O('M200,220 L200,250') + E(200,260,10,14),  O('M0,0 L0,0')],
   labels: [LB(200,40,300,20,L('Marker bead'),'r'), LB(290,130,340,150,L('Beads'),'r'), LB(200,260,300,270,L('Tassel'),'r')].map((x) => x) }) },
]; };
