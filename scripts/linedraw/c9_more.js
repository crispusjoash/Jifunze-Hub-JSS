// More science, geography, agriculture, art and technology drawings
module.exports = (h) => { const { P, O, C, E, R, LN, PG, DASH, T, ARR, LB } = h; return [
 { key: 'photosynthesis', title: 'Photosynthesis in a leaf', rx: 'photosynthesis|chlorophyll|carbon dioxide and water|light energy and chlorophyll|makes its own food', draw: (L) => ({
   layers: [P('M120,150 C150,70 290,70 330,150 C290,230 150,230 120,150 Z') + O('M120,150 L330,150 M200,150 L230,110 M240,150 L270,184', 2), O('M120,150 L60,150', 5), C(70,40,22) + [0,1,2,3,4,5,6,7].map((i) => LN(70 + 28 * Math.cos(i * Math.PI / 4),40 + 28 * Math.sin(i * Math.PI / 4),70 + 38 * Math.cos(i * Math.PI / 4),40 + 38 * Math.sin(i * Math.PI / 4),3)).join(''),
     ARR(150,50,200,100) + ARR(330,60,290,110) + ARR(270,120,360,70) + ARR(150,290,150,240) ],
   labels: [LB(70,40,10,10,L('Sunlight'),'r'), LB(330,60,360,30,L('Carbon dioxide in'),'r'), LB(340,72,380,100,L('Oxygen out'),'r'), LB(150,270,60,284,L('Water from the roots'),'r'), LB(240,150,300,200,L('Glucose (food) made in the leaf'),'r')].map((x) => x) }) },
 { key: 'food_chain_bw', title: 'A food chain', rx: 'food chain|food web|herbivores?|carnivores?|trophic level|primary consumer', draw: (L) => ({
   layers: [R(20,110,70,60,6) + T(55,146,'Grass','middle',16), R(120,110,70,60,6) + T(155,146,'Zebra','middle',16), R(220,110,70,60,6) + T(255,146,'Lion','middle',16), ARR(90,140,120,140,3) + ARR(190,140,220,140,3), R(310,110,70,60,6) + T(345,134,'Decom-','middle',13) + T(345,152,'posers','middle',13) + ARR(290,140,310,140,3)],
   labels: [LB(55,110,20,60,L('Producer'),'r'), LB(155,110,150,60,L('Primary consumer'),'r'), LB(255,110,260,60,L('Secondary consumer'),'r'), LB(345,170,340,230,L('Energy goes along the arrows'),'l'.replace('l','r'))].map((x) => x) }) },
 { key: 'circulation', title: 'Blood circulation (double circuit)', rx: 'circulatory system|blood circulation|double circulation|pulmonary circulation|systemic circulation|blood flows', draw: (L) => ({
   layers: [R(160,120,80,70,16), C(70,70,30) + C(330,70,30) + C(70,230,30) + C(330,230,30), O('M160,140 C100,140 70,120 70,100 M240,140 C300,140 330,120 330,100 M70,40 C70,10 150,10 200,120 M330,40 C330,10 250,10 200,120 M70,200 C70,170 130,170 160,180 M330,200 C330,170 270,170 240,180', 3),
     ARR(120,22,150,50,0) + ARR(280,18,260,36,0)],
   labels: [LB(200,155,200,284,L('Heart'),'r'), LB(70,70,10,16,L('Lungs'),'r'), LB(330,230,340,284,L('Body organs'),'l'.replace('l','r'))].map((x) => x) }) },
 { key: 'neuron', title: 'A nerve cell (neurone)', rx: 'neurone|neuron|nerve cell|axon|dendrite|synapse|nervous system', draw: (L) => ({
   layers: [C(90,150,34) + C(90,150,12,'#fff',2), O('M62,130 L20,100 M58,150 L10,150 M62,170 L20,200 M80,120 L70,80 M104,124 L120,90', 3), O('M124,150 L320,150', 7) + R(150,140,36,20,8) + R(200,140,36,20,8) + R(250,140,36,20,8), O('M320,150 L350,120 M320,150 L350,150 M320,150 L350,180', 3)],
   labels: [LB(90,150,60,230,L('Cell body'),'r'), LB(20,100,20,40,L('Dendrites'),'r'), LB(160,150,150,80,L('Axon'),'r'), LB(268,140,300,100,L('Myelin sheath'),'r'), LB(350,150,380,230,L('Nerve ending'),'l'.replace('l','r'))].map((x) => x) }) },
 { key: 'balanced_diet', title: 'A balanced diet plate', rx: 'balanced diet|food groups|food pyramid|plate of food', draw: (L) => ({
   layers: [C(200,150,110) + C(200,150,100,'none',1.5), LN(200,50,200,250,3) + LN(200,150,300,100,3) + LN(200,150,300,200,3), LN(200,150,100,150,3)],
   labels: [T(250,74,'Vegetables','middle',14), T(260,170,'Starchy foods','middle',13), T(150,100,'Proteins','middle',14), T(150,210,'Fruits','middle',14), T(258,236,'Dairy','middle',14), LB(200,150,330,150,L('Water (drink often)'),'r')].map((x) => x) }) },
 { key: 'volcano', title: 'A volcano (section)', rx: 'volcano|crater|vent|magma chamber|lava|volcanic mountain|mt kenya was formed', draw: (L) => ({
   layers: [PG('20,250 380,250 380,230 260,120 230,90 170,90 140,120 20,230', '#fff'), PG('170,90 230,90 214,70 186,70', '#fff') + O('M200,250 L200,100', 14), E(200,260,90,24,'#fff') + O('M170,70 C180,40 190,30 186,10 M220,70 C210,40 214,30 220,10', 3) + C(176,20,0)],
   labels: [LB(200,70,300,30,L('Crater'),'r'), LB(200,170,300,150,L('Vent (pipe)'),'r'), LB(200,262,300,284,L('Magma chamber'),'r'), LB(150,130,40,100,L('Layers of lava and ash'),'r'), LB(206,44,300,14,L('Ash cloud'),'r')].map((x) => x) }) },
 { key: 'rift_valley', title: 'A rift valley (normal faulting)', rx: 'rift valley|faulting|fault line|escarpment|block mountains', draw: (L) => ({
   layers: [PG('20,90 120,90 160,190 240,190 280,90 380,90 380,250 20,250', '#fff'), O('M120,90 L160,190 M280,90 L240,190', 3), ARR(40,60,0,60,2) + ARR(360,60,400,60,2)],
   labels: [LB(60,90,10,40,L('Plateau'),'r'), LB(140,140,10,200,L('Fault line'),'r'), LB(200,190,150,240,L('Floor of the valley'),'r'), LB(124,100,100,16,L('Escarpment'),'r'), LB(320,90,330,40,L('Plateau'),'r'), T(200,288,'Normal-fault rift (schematic; not to scale)','middle',11,false)].map((x) => x) }) },
 { key: 'river_profile', title: 'A river from source to mouth', rx: 'river source|river mouth|tributary|meander|waterfall|river valley|course of a river|delta', draw: (L) => ({
   layers: [O('M30,40 C80,60 80,100 130,110 C180,120 200,90 230,120 C260,150 220,190 260,200 C300,210 330,210 360,260', 6), O('M60,160 C90,140 110,120 130,110', 3) + O('M300,60 C280,100 250,110 230,120', 3), R(40,236,320,10,0) ],
   labels: [LB(30,40,10,16,L('Source'),'r'), LB(80,130,10,200,L('Tributary'),'r'), LB(250,140,330,130,L('Meander'),'r'), LB(360,260,330,284,L('Mouth'),'r')].map((x) => x) }) },
 { key: 'one_point_perspective', title: 'One-point perspective drawing', rx: 'vanishing point|horizon line|one.point perspective|perspective drawing', draw: (L) => ({
   layers: [LN(20,120,380,120,2) + C(200,120,4,'#000',1), R(130,150,80,80,0), O('M130,150 L200,120 M210,150 L200,120 M130,230 L200,120 M210,230 L200,120', 1.5) + DASH('M130,150 L200,120') , PG('150,160 190,160 170,140 130,140','#fff',0)],
   labels: [LB(200,120,300,60,L('Vanishing point'),'r'), LB(20,120,10,100,L('Horizon line'),'r'), LB(170,190,300,250,L('Front of the box'),'r'), LB(165,135,60,50,L('Guide lines'),'r')].map((x) => x) }) },
 { key: 'figure_proportions', title: 'Proportions of the human figure', rx: 'proportion|human figure|figure drawing|head lengths|eight heads|stick figure|gesture drawing', draw: (L) => ({
   layers: [LN(160,20,240,20,2) + [0,1,2,3,4,5,6,7,8].map((i) => LN(160,20 + i * 30,240,20 + i * 30,1.2)).join(''), E(200,50,16,22) + O('M200,72 L200,160 M200,84 L150,140 M200,84 L250,140 M200,160 L176,260 M200,160 L224,260', 5), DASH('M160,20 L160,260') + DASH('M240,20 L240,260')],
   labels: [LB(216,50,290,40,L('Head = 1 unit'),'r'), LB(200,110,290,100,L('Chest (2 units)'),'r'), LB(200,180,290,190,L('Hips (4 units)'),'r'), LB(200,260,290,270,L('Feet (8 units)'),'r')].map((x) => x) }) },
 { key: 'oblique_cube', title: 'Oblique drawing of a cube', rx: 'oblique|oblique projection|oblique drawing|cabinet projection|receding lines', draw: (L) => ({
   // Cabinet projection: true square front and half-length receding edges at 45 degrees.
   layers: [R(100,130,140,140,0),
     O('M100,130 L149.5,80.5 M240,130 L289.5,80.5 M240,270 L289.5,220.5', 1.5),
     O('M149.5,80.5 L289.5,80.5 L289.5,220.5 L240,270',3) + DASH('M100,270 L149.5,220.5 L149.5,80.5 M149.5,220.5 L289.5,220.5'),
     O('M240,130 L289.5,80.5 M240,270 L289.5,220.5',3) ],
   labels: [T(200,24,L('Cabinet oblique: cube'),'middle',18),
     LB(110,196,14,166,L('True square front'),'r'),
     LB(267,105,285,57,L('Half-depth edge'),'r'),
     T(313,141,'45°','middle',17),
     O('M240,130 H278 M264,130 A24,24 0 0 0 257,113',1.3),
     T(205,296,L('Hidden edges are dashed'),'middle',15)] }) },
 { key: 'wood_joints', title: 'Common wood joints', rx: 'wood joint|butt joint|mitre joint|dovetail|halving joint|mortise|tenon|dowel joint|joining wood', draw: (L) => ({
   // finger (box) joint: square fingers; dovetail: the tails flare (wider at the end), so the joint cannot be pulled apart. Drawn and named separately.
   layers: [R(30,50,80,36,0) + R(70,86,36,80,0), PG('160,50 260,50 240,90 180,90','#fff') + PG('160,50 180,90 200,170 150,170', '#fff'),
     R(296,50,84,72,0) + O('M296,86 L310,86 L310,50 M324,50 L324,86 L338,86 L338,50 M352,50 L352,86 L366,86 L366,50', 2) + R(40,200,100,26,0) + R(40,226,100,26,0) + [0,1].map((i) => C(70 + i * 40,226,6,'#fff',2)).join('') +
     R(226,200,70,52,0) + R(296,200,70,52,0) + PG('296,214 326,206 326,246 296,238', '#fff', 2.5) + '<line x1="296" y1="217" x2="296" y2="235" stroke="#fff" stroke-width="5"/>'],
   labels: [T(70,186,L('Butt joint'),'middle',14), T(205,190,L('Mitre joint (45°)'),'middle',14), T(338,140,L('Finger (box) joint'),'middle',14), T(90,276,L('Dowel joint'),'middle',14), T(296,276,L('Dovetail joint (flared tail)'),'middle',14)].map((x) => x) }) },
 { key: 'eclipse', title: 'Eclipses of the sun and the moon', rx: 'eclipse|umbra|penumbra|new moon|full moon|phases of the moon|moon orbits the earth', draw: (L) => ({
   layers: [C(50,150,36) + O('M50,150 L0,150', 0), C(190,150,12) + C(300,150,22), PG('202,142 300,126 300,174 202,158','#fff',0) + DASH('M86,125 L300,128') + DASH('M86,175 L300,172'), O('M50,150 L190,150 L300,150', 1)],
   labels: [LB(50,150,20,40,L('Sun'),'r'), LB(190,150,150,230,L('Moon'),'r'), LB(300,150,330,80,L('Earth'),'l'.replace('l','r')), LB(240,150,300,240,L('Shadow (umbra)'),'r')].map((x) => x) }) },
 { key: 'solar_system', title: 'The solar system', rx: 'solar system|planets|orbit|mercury|venus|jupiter|saturn|sun is a star', draw: (L) => ({
   // all eight planets in order from the Sun; sizes and distances are not to scale (said on the drawing)
   layers: [C(20,150,34), [86,112,140,166,210,262,316,362].map((x, i) => C(x,150,[3,5,5,4,15,12,8,8][i],'#fff',2)).join('') + E(262,150,22,5,'none',2), [86,112,140,166,210,262,316,362].map((x, i) => LN(x,i % 2 ? 160 : 140,x,i % 2 ? 200 : 100,1.2)).join('')],
   labels: [T(20,206,L('Sun'),'middle',14), ...[['Mercury',86],['Venus',112],['Earth',140],['Mars',166],['Jupiter',210],['Saturn',262],['Uranus',316],['Neptune',362]].map(([n, x], i) => T(x,i % 2 ? 216 : 92,L(n),'middle',13)), T(200,284,L('Not to scale'),'middle',13,false)].map((x) => x) }) },
 { key: 'electromagnet', title: 'An electromagnet', rx: 'electromagnet|solenoid|coil of wire|iron core|magnetic effect of a current', draw: (L) => ({
   layers: [R(120,110,160,60,0) + [0,1,2,3,4,5,6,7].map((i) => O(`M${130 + i * 20},100 L${140 + i * 20},180`, 3)).join(''), O('M120,140 L60,140 L60,230 L160,230 M280,140 L340,140 L340,230 L240,230', 3) + R(160,216,80,28,0) + LN(180,220,180,240,6) + LN(196,224,196,236,3),  O('M130,60 L270,60', 0) + [0,1,2].map((i) => ARR(150 + i * 40,60,170 + i * 40,60,2)).join('')],
   labels: [LB(200,140,300,100,L('Iron core'),'r'), LB(160,100,20,60,L('Coil of insulated wire'),'r'), LB(200,230,300,266,L('Battery'),'r'), LB(60,190,10,150,L('Wire'),'r')].map((x) => x) }) },
 { key: 'convection', title: 'Convection currents', rx: 'convection|convection currents|conduction|radiation|heat transfer|sea breeze|land breeze', draw: (L) => ({
   layers: [R(90,50,220,180,10) + R(150,240,100,24,0) + PG('180,240 220,240 210,222 190,222', '#fff'), O('M130,110 C130,70 270,70 270,110 C270,170 270,190 270,200 M270,200 C270,230 130,230 130,200 C130,170 130,130 130,110', 0) + ARR(200,80,260,80,3) + ARR(285,100,285,180,0) + ARR(250,210,150,210,3) + ARR(115,180,115,100,3),  O('M150,264 L150,284 M250,264 L250,284', 0) + C(200,260,0)],
   labels: [LB(120,140,10,140,L('Hot water rises'),'r'), LB(285,140,330,140,L('Cool water sinks'),'r'), LB(200,252,300,284,L('Heat source'),'r')].map((x) => x) }) },
 { key: 'reflection_mirror', title: 'Reflection in a plane mirror', rx: 'normal line|plane mirror|law of reflection|angle of incidence|angle of reflection|reflected ray|incident ray', draw: (L) => ({
   layers: [LN(60,200,340,200,5) + [0,1,2,3,4,5,6,7,8,9,10,11,12,13].map((i) => LN(66 + i * 20,200,56 + i * 20,214,2)).join(''), DASH('M200,200 L200,40'), ARR(100,80,196,198,3) + ARR(204,198,300,80,3)],
   labels: [LB(200,100,210,30,L('Normal'),'r'), LB(150,140,30,140,L('Incident ray'),'r'), LB(250,140,330,140,L('Reflected ray'),'r'), LB(200,200,200,262,L('Mirror'),'r'), T(168,184,'i','middle',16), T(232,184,'r','middle',16)].map((x) => x) }) },
 { key: 'grafting', title: 'Cleft grafting', rx: 'graft|grafting|scion|rootstock|cleft graft|budding|propagation|union of the graft', draw: (L) => ({
   layers: [O('M160,270 L160,170 M240,270 L240,170 M160,170 L200,200 L240,170', 6), O('M200,200 L200,120 M180,80 L200,120 L220,80', 0) + PG('180,160 200,200 220,160','#fff',3) + O('M200,150 L200,30 M200,60 L170,40 M200,80 L232,56', 4) + P('M160,30 C160,10 190,20 190,40 Z') + P('M240,26 C240,6 210,16 210,36 Z'),  R(190,170,20,30,0) + O('M176,180 L224,180', 3)],
   labels: [LB(200,60,300,20,L('Scion (cutting from a good tree)'),'r'), LB(200,185,300,170,L('Graft union (tied with tape)'),'r'), LB(160,230,60,260,L('Rootstock'),'r'), LB(230,230,300,250,L('Roots'),'r')].map((x) => x) }) },
 { key: 'seedbed', title: 'A nursery seedbed', rx: 'seedbed|nursery bed|seed bed|raising seedlings', draw: (L) => ({
   layers: [R(60,170,280,50,0) + [0,1,2,3,4,5].map((i) => LN(80 + i * 44,170,80 + i * 44,220,1)).join(''), [0,1,2,3,4,5].map((i) => O(`M${88 + i * 44},170 L${88 + i * 44},150 M${88 + i * 44},158 L${80 + i * 44},150 M${88 + i * 44},158 L${96 + i * 44},150`,3)).join(''), LN(40,90,360,90,4) + LN(60,90,60,170,4) + LN(340,90,340,170,4) + DASH('M60,100 L340,100')],
   labels: [LB(200,90,300,50,L('Shade (grass or net)'),'r'), LB(130,160,30,130,L('Seedlings in rows'),'r'), LB(200,200,300,260,L('Raised bed (fine soil)'),'r'), LB(60,130,10,170,L('Stake'),'r')].map((x) => x) }) },
 { key: 'crop_rotation', title: 'Crop rotation plan', rx: 'crop rotation|rotate crops|rotation of crops|fallow|legume in the rotation|plots? [abc]', draw: (L) => ({
   layers: [[0,1,2,3].map((i) => R(30 + i * 90,70,80,70,0)).join(''), [0,1,2].map((i) => ARR(112 + i * 90,106,128 + i * 90,106,2)).join(''), [0,1,2,3].map((i) => R(30 + i * 90,170,80,70,0)).join('') + [0,1,2].map((i) => ARR(112 + i * 90,206,128 + i * 90,206,2)).join('')],
   labels: [T(70,110,'Maize','middle',14), T(160,110,'Beans','middle',14), T(250,110,'Cabbage','middle',14), T(340,110,'Fallow','middle',14), T(70,60,'Year 1','middle',14), T(70,160,'Year 2','middle',14), T(70,210,'Beans','middle',14), T(160,210,'Cabbage','middle',14), T(250,210,'Fallow','middle',14), T(340,210,'Maize','middle',14), T(200,270,L('Each plot gets a different crop each year'),'middle',14)].map((x) => x) }) },
 { key: 'electric_plug', title: 'A three-pin plug, cover removed (wiring side)', rx: 'three.pin plug|live wire|neutral wire|earth wire|wiring a plug', draw: (L) => ({
   // BS 1363 plug used in Kenya, seen from the back with the cover off and the cable at the bottom: earth at the top, live (with the fuse) bottom right, neutral bottom left
   layers: [R(100,30,200,200,16), C(200,70,14) + C(150,150,14) + C(250,150,14) + R(236,84,28,48,6) + R(172,196,56,12,3), O('M200,230 L200,290', 14),
     O('M200,196 C200,150 200,110 200,84', 3) + O('M192,196 C170,180 150,176 150,164', 3) + O('M208,196 C230,180 250,176 250,164', 3)],
   labels: [LB(200,70,330,40,L('Earth (green-yellow)'),'r'), LB(150,150,40,120,L('Neutral (blue)'),'r'), LB(250,150,330,160,L('Live (brown)'),'r'), LB(250,100,330,100,L('Fuse (on the live side)'),'r'), LB(200,202,330,220,L('Cord grip'),'r'), LB(200,270,300,280,L('Cable'),'r')].map((x) => x) }) },
 { key: 'heating_cooling_curve', title: 'A heating curve', rx: 'heating curve|melting point|boiling point|latent heat|temperature against time', draw: (L) => ({
   layers: [ARR(60,260,60,20,2) + ARR(60,260,370,260,2), O('M60,230 L120,170 L160,170 L220,70 L260,70 L330,20', 4), DASH('M60,170 L120,170') + DASH('M60,70 L220,70')],
   labels: [T(30,40,'Temp','middle',14), T(350,284,'Time','middle',14), LB(140,170,200,226,L('Melting (solid + liquid)'),'r'), LB(240,70,290,120,L('Boiling (liquid + gas)'),'r'), LB(90,200,0,230,L('Solid'),'r')].map((x) => x) }) },
 { key: 'sound_wave_ear', title: 'How sound travels', rx: 'sound waves|vibration|sound travels|loudspeaker|tuning fork|compression and rarefaction', draw: (L) => ({
   layers: [PG('30,110 60,110 90,60 90,240 60,190 30,190', '#fff') + R(30,110,30,80,0), [0,1,2,3,4,5,6,7,8,9,10,11,12].map((i) => LN(120 + i * 18,100,120 + i * 18,200,i % 4 === 0 ? 3 : 1)).join(''), ARR(120,260,330,260,3)],
   labels: [LB(60,150,10,40,L('Source (vibrating)'),'r'), LB(138,150,150,60,L('Compression (crowded)'),'r'), LB(174,150,260,40,L('Rarefaction (spread out)'),'r'), LB(230,260,230,284,L('Direction of sound'),'r')].map((x) => x) }) },
]; };
