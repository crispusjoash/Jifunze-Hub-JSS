// Plain drawings of buildings and objects of worship (Religious Education), and a few common objects
module.exports = (h) => { const { P, O, C, E, R, LN, PG, DASH, T, ARR, LB } = h; return [
 { key: 'church', title: 'A church building', rx: 'parts of a church|church building|altar|steeple|pulpit', draw: (L) => ({
   layers: [R(100,130,200,120,0) + PG('90,130 200,70 310,130','#fff'), R(170,184,60,66,0) + R(116,160,36,40,0) + R(248,160,36,40,0), R(186,20,28,60,0) + LN(200,0,200,28,0) + LN(188,30,212,30,3) + LN(200,14,200,50,3)],
   labels: [LB(200,50,300,20,L('Cross on the steeple'),'r'), LB(250,100,320,90,L('Roof'),'r'), LB(200,220,320,230,L('Main door'),'r'), LB(134,180,30,200,L('Window'),'r')].map((x) => x) }) },
 { key: 'mosque', title: 'A mosque', rx: 'parts of a mosque|minaret|mihrab|dome of the mosque|prayer hall', draw: (L) => ({
   layers: [R(110,150,180,100,0) + O('M130,150 C130,80 270,80 270,150', 3), R(300,60,26,190,0) + PG('296,60 313,24 330,60','#fff'), R(180,186,40,64,20) + R(130,176,26,34,12) + R(244,176,26,34,12) + C(313,10,0) + O('M200,70 L200,50 M190,56 Q200,40 210,56',2)],
   labels: [LB(200,86,60,30,L('Dome'),'r'), LB(313,40,350,14,L('Minaret'),'r'), LB(200,220,300,282,L('Entrance'),'r'), LB(143,192,30,230,L('Window'),'r')].map((x) => x) }) },
 { key: 'quran_stand', title: 'A Quran stand (rehal) and Quran', rx: 'rehal|quran stand', draw: (L) => ({
   // side view: two boards cross in an X; the open Quran rests in the V at the top, off the floor
   layers: [PG('122,104 136,96 286,246 272,254', '#fff') + PG('278,104 264,96 114,246 128,254', '#fff') + C(200,175,4,'#000'), P('M200,140 C176,116 146,104 112,104 L112,74 C146,74 176,86 200,110 Z') + P('M200,140 C224,116 254,104 288,104 L288,74 C254,74 224,86 200,110 Z'), O('M126,86 C152,88 172,96 190,110 M126,96 C152,98 172,106 190,120 M274,86 C248,88 228,96 210,110 M274,96 C248,98 228,106 210,120', 1.6)],
   labels: [LB(150,92,40,40,L('Open Quran'),'r'), LB(236,140,330,120,L('Stand (rehal)'),'r'), LB(200,175,330,200,L('Boards cross here'),'r'), LB(279,250,300,280,L('Folded legs on the floor'),'r')].map((x) => x) }) },
 { key: 'bible', title: 'The Bible', rx: 'parts of the bible|structure of the bible|books of the bible|old testament and (the )?new testament', draw: (L) => ({
   layers: [R(110,50,180,200,6) + R(122,50,0,200,0), LN(130,50,130,250,3) + LN(110,70,290,70,2) + LN(110,230,290,230,2), LN(200,100,200,160,5) + LN(176,126,224,126,5)],
   labels: [LB(200,126,300,40,L('Cross on the cover'),'r'), LB(130,150,30,200,L('Spine'),'r'), LB(250,230,310,262,L('Cover'),'r')].map((x) => x) }) },
 { key: 'cross', title: 'The cross', rx: 'the cross of jesus|crucifix|calvary|golgotha|symbol of the cross', draw: (L) => ({
   // the hill is drawn as its own shape so its label points at ground, not at the beam
   layers: [P('M40,290 C110,236 160,224 200,224 C240,224 290,236 360,290 Z'), R(184,30,32,204,0) + R(120,90,160,32,0), O('M200,30 L200,234 M120,106 L280,106', 0)],
   labels: [LB(200,50,300,30,L('Upright beam'),'r'), LB(130,106,40,60,L('Cross beam'),'r'), LB(100,272,36,205,L('Hill of Calvary (Golgotha)'),'l')].map((x) => x) }) },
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
