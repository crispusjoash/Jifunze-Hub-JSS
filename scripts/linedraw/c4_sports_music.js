// Courts, tracks, instruments (Creative Arts and Sports)
module.exports = (h) => { const { P, O, C, E, R, LN, PG, DASH, T, ARR, LB } = h; return [
 { key: 'netball_court', title: 'A netball court', rx: 'netball court|goal circle|goal third|centre third|goal post|netball', draw: (L) => ({
   layers: [R(40,40,320,200,0), LN(147,40,147,240) + LN(253,40,253,240), C(200,140,10,'#fff',2),
     O('M40,140 A60,60 0 0 1 100,100 M40,140 A60,60 0 0 0 100,180', 0) + O('M40,90 A70,70 0 0 1 40,190 Z', 2).replace('Z','') + O('M360,90 A70,70 0 0 0 360,190', 2) + LN(30,140,40,140,4) + LN(360,140,370,140,4)],
   labels: [LB(94,60,40,20,L('Goal third'),'r'), LB(200,60,170,20,L('Centre third'),'r'), LB(306,60,300,20,L('Goal third'),'l'.replace('l','r')), LB(60,140,40,262,L('Goal circle'),'r'), LB(200,140,200,262,L('Centre circle'),'r'), LB(366,140,350,284,L('Goal post'),'l'.replace('l','r'))].map((x) => x) }) },
 { key: 'volleyball_court', title: 'A volleyball court', rx: 'volleyball court|volleyball|attack line|service area|net height|serve and volley', draw: (L) => ({
   layers: [R(60,50,280,200,0) + LN(200,50,200,250,4) + LN(200,30,200,50,0), LN(140,50,140,250) + LN(260,50,260,250), LN(200,40,200,260,6) + LN(30,150,60,150) + LN(340,150,370,150)],
   labels: [LB(200,150,200,16,L('Net'),'r'), LB(170,100,80,284,L('Attack line (3 m)'),'r'), LB(60,200,40,262,L('Side line'),'r'), LB(340,230,330,284,L('Back line'),'r'), LB(100,150,60,16,L('Team A'),'r'), LB(300,150,330,16,L('Team B'),'r')].map((x) => x) }) },
 { key: 'athletics_track', title: 'An athletics track', rx: 'athletics track|running track|lanes|staggered start|curved start|finish line|middle distance|relay', draw: (L) => ({
   layers: [R(60,60,280,180,90,'#fff',3) + R(80,80,240,140,70,'#fff',3), R(100,100,200,100,50,'#fff',2) + LN(200,60,200,80,3) + LN(110,150,290,150,0), LN(200,60,200,100,5) + LN(240,60,240,80,3) + O('M200,60 L200,100', 0)],
   labels: [LB(200,62,150,20,L('Finish line'),'r'), LB(70,150,10,150,L('Lane 1'),'r'), LB(340,150,360,150,L('Straight'),'r'), LB(100,100,10,20,L('Bend'),'r'), LB(200,200,200,276,L('Field events area'),'r')].map((x) => x) }) },
 { key: 'swimming_pool', title: 'A swimming pool (plan)', rx: 'swimming pool|lanes in the pool|pool length|breaststroke|water treading|diving', draw: (L) => ({
   layers: [R(40,60,320,170,0), [0,1,2,3].map((i) => DASH(`M40,${102 + i * 32} L360,${102 + i * 32}`)).join('') , LN(40,60,40,230,6) + LN(360,60,360,230,6) + C(200,150,0)],
   labels: [LB(60,80,10,40,L('Starting end'),'r'), LB(340,200,320,262,L('Turning end'),'r'), LB(200,118,100,262,L('Lane rope'),'r'), LB(200,64,200,40,L('Pool edge'),'r')].map((x) => x) }) },
 { key: 'football_pitch', title: 'A football pitch', rx: 'football pitch|football field|soccer|penalty area|centre circle|goal area|touchline', draw: (L) => ({
   layers: [R(40,40,320,220,0) + LN(200,40,200,260) + C(200,150,34,'none'), R(40,90,56,120,0) + R(40,120,22,60,0) + R(304,90,56,120,0) + R(338,120,22,60,0), C(200,150,3,'#000') + O('M96,126 A34,34 0 0 1 96,174') + O('M304,126 A34,34 0 0 0 304,174')],
   labels: [LB(200,184,200,284,L('Centre circle'),'r'), LB(70,150,30,284,L('Penalty area'),'r'), LB(50,150,10,16,L('Goal'),'r'), LB(200,40,230,16,L('Halfway line'),'r'), LB(360,200,350,284,L('Touchline'),'l'.replace('l','r'))].map((x) => x) }) },
 { key: 'basketball_court', title: 'A basketball court', rx: 'basketball court|free throw|three.point line|backboard|key area', draw: (L) => ({
   layers: [R(40,50,320,200,0) + LN(200,50,200,250) + C(200,150,30,'none'), R(40,100,80,100,0) + R(280,100,80,100,0) + C(120,150,24,'none') + C(280,150,24,'none'), O('M40,70 A100,90 0 0 1 40,230 M360,70 A100,90 0 0 0 360,230', 2) + LN(36,135,36,165,6) + LN(364,135,364,165,6)],
   labels: [LB(200,150,200,16,L('Centre circle'),'r'), LB(80,150,10,262,L('Free throw lane'),'r'), LB(36,150,10,16,L('Backboard'),'r'), LB(100,100,150,284,L('Three-point line'),'r')].map((x) => x) }) },
 { key: 'recorder', title: 'A descant recorder', rx: 'recorder|descant|fingering|thumb hole|mouthpiece|fipple', draw: (L) => ({
   layers: [R(120,130,240,40,16) + PG('120,130 80,142 80,158 120,170', '#fff') + R(88,132,16,36,0), [0,1,2,3,4,5,6].map((i) => C(160 + i * 30,150,7,i < 4 ? '#000' : '#fff',2.5)).join('') + C(140,134,0), R(100,126,24,8,2) + LN(146,126,146,114,3) + LN(154,126,154,114,3)],
   labels: [LB(90,150,40,100,L('Mouthpiece'),'r'), LB(200,150,200,210,L('Finger holes'),'r'), LB(146,114,150,60,L('Window'),'r'), LB(150,170,170,250,L('Thumb hole (back)'),'r'), LB(350,150,360,210,L('Bell'),'l'.replace('l','r'))].map((x) => x) }) },
 { key: 'piano_keys', title: 'Piano keyboard with note names', rx: 'piano|keyboard|octave|middle c|white keys|black keys|keys on the keyboard', draw: (L) => ({
   layers: [R(40,100,320,130,0) + [1,2,3,4,5,6,7].map((i) => LN(40 + i * 45.7,100,40 + i * 45.7,230,2)).join(''), [0,1,3,4,5].map((i) => R([69,115,206,252,298][[0,1,3,4,5].indexOf(i)] - 0,100,26,78,0,'#000',2)).join(''), ['C','D','E','F','G','A','B'].map((n, i) => T(63 + i * 45.7,218,n,'middle',18)).join('')],
   labels: [LB(82,140,40,40,L('Black key'),'r'), LB(130,210,10,262,L('White key'),'r'), LB(63,218,50,284,L('Middle C'),'r')].map((x) => x) }) },
 { key: 'drum', title: 'A drum', rx: 'drum head|drumhead|drum skin|membranophone|parts of a drum', draw: (L) => ({
   layers: [E(200,80,100,32) + O('M100,80 L100,220 Q200,260 300,220 L300,80', 3), O('M100,100 L160,214 L200,230 L240,214 L300,100 M100,140 L130,220 M300,140 L270,220', 2), PG('180,60 240,40 250,48 190,70', '#fff', 2) + PG('140,90 90,60 84,68 130,100', '#fff', 2)],
   labels: [LB(200,80,330,40,L('Drum head (skin)'),'r'), LB(300,160,330,150,L('Shell'),'r'), LB(160,180,40,200,L('Lacing (cords)'),'r'), LB(244,46,330,90,L('Drumstick'),'r')].map((x) => x) }) },
 { key: 'staff', title: 'The staff, treble and bass clef', rx: 'staff notation|the staff|stave|treble clef|bass clef|ledger line|time signature', draw: (L) => ({
   layers: [[0,1,2,3,4].map((i) => LN(60,60 + i * 16,350,60 + i * 16,2)).join('') + LN(350,60,350,124,3), [0,1,2,3,4].map((i) => LN(60,170 + i * 16,350,170 + i * 16,2)).join('') + LN(350,170,350,234,3), O('M90,150 C80,100 120,60 100,40 C86,30 80,60 98,90 C120,120 100,150 88,130 C78,110 120,100 112,126') + C(130,112,0), T(100,114,'𝄞','middle',60,false)],
   labels: [LB(200,76,150,20,L('Line (5 lines)'),'r'), LB(150,100,150,150,L('Space (4 spaces)'),'r'), LB(350,90,360,280,L('Bar line'),'l'.replace('l','r'))].map((x) => x) }) },
 { key: 'dance_formations', title: 'Folk dance formations', rx: 'folk dance|circle formation|line formation|dancers stand|dance formation|stage positions', draw: (L) => ({
   layers: [[0,1,2,3,4,5,6,7].map((i) => C(100 + 56 * Math.cos(i * Math.PI / 4),150 + 56 * Math.sin(i * Math.PI / 4),11)).join(''), [0,1,2,3,4].map((i) => C(210 + i * 34,70,11)).join('') + [0,1,2,3,4].map((i) => C(210 + i * 34,110,11)).join(''), [0,1,2].map((i) => C(260 + i * 40,190 + (i % 2) * 40,11)).join('')],
   labels: [LB(100,150,40,150,L('Circle'),'r'), LB(290,70,330,20,L('Lines (rows)'),'r'), LB(340,190,350,262,L('Zigzag'),'r')].map((x) => x) }) },
 { key: 'stage_plan', title: 'A stage plan', rx: 'stage plan|upstage|downstage|stage left|stage right|backstage', draw: (L) => ({
   layers: [R(60,40,280,140,0) + LN(60,40,340,40,6), R(110,200,180,50,0,'#fff',2) + T(200,232,'Audience','middle',16), [0,1,2].map((r) => [0,1,2].map((c) => LN(60 + c * 93,40 + r * 47,60 + c * 93,40 + r * 47,0)).join('')).join('') + DASH('M153,40 L153,180') + DASH('M247,40 L247,180') + DASH('M60,87 L340,87') + DASH('M60,134 L340,134')],
   // stage right and stage left are the actor's right and left when facing the audience, so seen from the audience they are reversed
   labels: [LB(100,60,10,30,L('Stage right'),'r'), LB(300,60,330,30,L('Stage left'),'r'), LB(200,60,200,16,L('Upstage (back)'),'r'), LB(200,160,330,190,L('Downstage (front)'),'r'), T(200,282,L("Right and left are the actor's, facing the audience"),'middle',13,false)].map((x) => x) }) },
]; };
