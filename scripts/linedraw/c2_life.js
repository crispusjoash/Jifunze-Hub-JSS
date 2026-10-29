// Plants, animals and cells
module.exports = (h) => { const { P, O, C, E, R, LN, PG, DASH, T, ARR, LB } = h; return [
 { key: 'flower', title: 'Parts of a flower', sw: true, sw_title: 'Sehemu za ua', rx: 'parts of a flower|petal|sepal|stamen|anther|carpel|stigma', rx_sw: 'sehemu za ua|petali|ua la', draw: (L) => ({
   layers: [O('M200,290 L200,150', 6) + P('M200,250 C150,250 130,220 120,200 C160,200 190,216 200,236 Z'), P('M170,150 C160,176 240,176 230,150 L222,156 L178,156 Z'),
     P('M200,150 C140,140 100,100 120,60 C150,80 190,100 200,150 Z') + P('M200,150 C260,140 300,100 280,60 C250,80 210,100 200,150 Z') + P('M200,150 C170,110 170,60 200,36 C230,60 230,110 200,150 Z'),
     LN(200,150,200,80,3) + C(200,76,7,'#fff') + LN(176,146,160,86,2) + E(158,80,6,10,'#fff',2,-14) + LN(224,146,240,86,2) + E(242,80,6,10,'#fff',2,14)],
   labels: [LB(200,76,300,40,L('Stigma'),'r'), LB(200,110,300,100,L('Style'),'r'), LB(158,80,60,56,L('Anther'),'l'), LB(130,110,40,130,L('Petal'),'l'), LB(200,166,300,160,L('Ovary'),'r'), LB(200,160,60,170,L('Sepal'),'l'), LB(200,270,300,260,L('Stem'),'r'), LB(150,218,60,240,L('Leaf'),'l')] }) },
 { key: 'seed_bean', title: 'A bean seed (section)', sw: true, sw_title: 'Mbegu ya maharagwe', rx: 'bean seed|seed coat|testa|cotyledon|radicle|plumule|micropyle|structure of a seed|germination', rx_sw: 'mbegu ya|maharagwe', draw: (L) => ({
   layers: [P('M100,150 C100,70 300,70 300,150 C300,230 100,230 100,150 Z') + O('M110,150 C110,86 290,86 290,150', 1.5), P('M120,150 C120,100 200,96 200,150 C200,200 120,200 120,150 Z') + P('M280,150 C280,100 200,96 200,150 C200,200 280,200 280,150 Z'),
     P('M200,120 L200,76 L212,76 L212,120 Z', '#fff', 2) + P('M180,170 C170,196 180,214 196,214 C206,214 206,190 200,170 Z', '#fff', 2)],
   labels: [LB(120,110,40,60,L('Seed coat'),'l'), LB(150,150,40,170,L('Cotyledon'),'l'), LB(206,98,300,60,L('Plumule (shoot)'),'r'), LB(190,196,300,230,L('Radicle (root)'),'r')] }) },
 { key: 'leaf_section', title: 'A section through a leaf', rx: 'palisade|spongy mesophyll|stomata|guard cell|cross.section of a leaf|section of a leaf|leaf structure', draw: (L) => ({
   layers: [R(40,40,320,20,0) + R(40,200,320,20,0), R(40,60,320,56,0) + [0,1,2,3,4,5,6,7,8,9].map((i) => E(56 + i * 30, 88, 10, 24, '#fff', 2)).join(''), R(40,116,320,84,0) + [0,1,2,3,4,5,6].map((i) => E(66 + i * 44, 158, 18, 12, '#fff', 2)).join(''),
     E(200,210,16,10,'#fff',2) + C(200,210,5,'#fff',2) + R(262,110,50,34,12,'#fff')],
   labels: [LB(100,50,10,20,L('Upper epidermis'),'r'), LB(130,88,10,120,L('Palisade cells'),'r'), LB(196,160,10,262,L('Spongy mesophyll'),'r'), LB(200,212,230,276,L('Stoma and guard cells'),'r'), LB(300,128,330,60,L('Vein'),'r')].map((x) => x) }) },
 { key: 'roots', title: 'Tap root and fibrous root', rx: 'tap root|taproot|fibrous root|root hair|types of roots|root system', draw: (L) => ({
   layers: [LN(20,110,380,110,2) + O('M100,110 L100,60 M100,60 C90,40 80,40 70,44 M100,60 C110,40 120,40 130,44', 5), O('M100,110 L100,250', 7) + O('M100,140 L60,170 M100,170 L140,200 M100,200 L64,226 M100,150 L140,160', 4),
     O('M290,110 L290,60 M290,60 C280,40 270,40 260,44 M290,60 C300,40 310,40 320,44', 5) + O('M290,110 L246,200 M290,110 L270,230 M290,110 L292,240 M290,110 L320,226 M290,110 L340,190', 3)],
   labels: [LB(100,220,10,276,L('Main (tap) root'),'r'), LB(60,170,6,160,L('Lateral root'),'r'), LB(292,230,230,284,L('Fibrous roots'),'r'), LB(100,80,10,40,L('Stem'),'r'), LB(30,110,50,96,L('Soil level'),'r')].map((x) => x) }) },
 { key: 'plant_cell', title: 'A plant cell', rx: 'plant cell|cell wall|chloroplast|vacuole|nucleus|cell membrane|cytoplasm', draw: (L) => ({
   layers: [R(60,40,280,220,18,'#fff',5), R(70,50,260,200,14,'#fff',2), E(210,160,110,76,'#fff',2), C(130,110,24,'#fff') + C(130,110,8,'#fff',2), E(300,92,22,12,'#fff',2) + E(310,200,22,12,'#fff',2) + E(104,206,22,12,'#fff',2)],
   labels: [LB(66,60,10,26,L('Cell wall'),'r'), LB(78,96,6,150,L('Cell membrane'),'r'), LB(130,110,10,270,L('Nucleus'),'r'), LB(210,160,300,120,L('Vacuole'),'r').replace('r','r'), LB(300,92,350,56,L('Chloroplast'),'r'), LB(250,230,330,262,L('Cytoplasm'),'r')].map((x) => x) }) },
 { key: 'animal_cell', title: 'An animal cell', rx: 'animal cell|cell membrane|nucleus|mitochondri|ribosome', draw: (L) => ({
   layers: [P('M80,150 C80,60 160,36 240,50 C330,64 350,160 300,224 C250,280 120,270 90,210 C84,190 80,170 80,150 Z', '#fff', 4), C(190,150,40,'#fff') + C(190,150,13,'#fff',2), E(290,120,20,10,'#fff',2,-20) + E(130,210,20,10,'#fff',2,20) + E(120,100,16,8,'#fff',2,40) + E(270,210,16,8,'#fff',2,-30)],
   labels: [LB(85,150,10,150,L('Cell membrane'),'r'), LB(190,150,320,262,L('Nucleus'),'l'), LB(290,120,350,86,L('Mitochondrion'),'r'), LB(230,190,350,200,L('Cytoplasm'),'r')] }) },
 { key: 'insect', title: 'An insect (grasshopper)', rx: 'parts of an insect|grasshopper|thorax|compound eye|antennae', draw: (L) => ({
   layers: [E(110,130,30,24) + E(190,130,38,22) + E(290,134,58,22), O('M92,114 Q70,70 40,60 M104,110 Q100,60 80,40', 3) + C(94,124,5,'#fff',2), O('M180,148 L160,210 L130,214 M200,148 L206,214 L230,240 M170,148 L130,196', 4) + O('M220,150 L260,236 L300,244 L330,276', 5),
     P('M170,112 C230,60 330,70 370,110 C300,126 230,126 170,112 Z', '#fff', 2) + O('M240,100 L330,106', 1.5)],
   labels: [LB(60,60,10,34,L('Antennae'),'r'), LB(96,124,10,150,L('Compound eye'),'r'), LB(190,128,100,20,L('Thorax'),'r'), LB(300,140,330,170,L('Abdomen'),'r'), LB(300,92,320,40,L('Wing'),'r'), LB(300,244,330,276,L('Jumping leg'),'r')].map((x) => x) }) },
 { key: 'fish', title: 'A fish (tilapia)', rx: 'parts of a fish|tilapia|gills|dorsal fin|fish scales', draw: (L) => ({
   layers: [P('M70,150 C110,90 250,80 310,150 C250,220 110,210 70,150 Z') + P('M310,150 L370,100 L360,150 L370,200 Z'), P('M130,100 C170,60 230,60 250,92 Z') + P('M150,200 L190,240 L220,200 Z') + P('M180,176 L214,214 L226,176 Z', '#fff', 2) + P('M180,114 L230,126', '#fff', 1),
     O('M120,120 C106,140 106,160 120,180', 3) + C(94,140,6,'#fff',2) + O('M70,152 L90,152', 3) + O('M150,120 C150,150 150,160 150,180 M170,120 L170,184 M190,120 L190,184', 1)],
   labels: [LB(94,140,10,100,L('Eye'),'r'), LB(124,150,10,230,L('Gill cover'),'r'), LB(190,80,160,40,L('Dorsal fin'),'r'), LB(200,214,170,276,L('Pelvic fin'),'r'), LB(340,150,380,230,L('Tail fin'),'l'), LB(240,150,300,40,L('Scales'),'r')].map((x) => x) }) },
 { key: 'frog', title: 'A frog', rx: 'frog|amphibian|tadpole|life cycle of a frog|webbed feet', draw: (L) => ({
   layers: [P('M120,130 C150,70 250,70 290,130 C300,180 240,210 200,210 C150,210 110,180 120,130 Z'), P('M150,100 C130,60 170,50 180,80 M250,100 C270,60 230,50 220,80', '#fff', 3) + C(160,72,12) + C(240,72,12) + C(160,72,4,'#000',1) + C(240,72,4,'#000',1) + O('M170,114 Q200,128 230,114', 3),
     O('M130,170 L90,210 L50,214 M70,214 L56,236 M70,214 L84,238 M290,170 L330,210 L368,214 M350,214 L364,236 M350,214 L336,240', 6) + O('M170,200 L140,262 L90,276 M230,200 L260,262 L310,276', 6)],
   labels: [LB(240,72,300,30,L('Eye'),'r'), LB(200,118,340,110,L('Nostril and mouth'),'l'), LB(60,214,10,262,L('Webbed foot'),'r'), LB(200,170,300,230,L('Body'),'l'), LB(100,266,40,290,L('Hind leg'),'r')].map((x) => x) }) },
 { key: 'bird_hen', title: 'A hen', sw: true, sw_title: 'Kuku', rx: 'parts of a (hen|bird|chicken)|comb and wattle|wattle|feathers of a hen', rx_sw: 'kuku|ndege', draw: (L) => ({
   layers: [E(200,160,86,60,'#fff',3,-12), P('M110,130 C80,90 100,50 130,56 C150,60 160,90 150,120 Z') + C(124,78,5,'#000',1) + PG('96,80 70,90 96,98') ,
     P('M110,52 L116,30 L126,48 L136,26 L142,50 L150,40 L146,62 Z') + P('M100,104 C90,130 100,140 108,130 Z'), P('M280,150 C320,120 340,90 360,100 C350,130 330,170 290,190 Z') + O('M180,214 L172,266 M172,266 L150,278 M172,266 L172,282 M172,266 L192,278 M220,214 L228,266 M228,266 L206,278 M228,266 L228,282 M228,266 L248,278', 4) + O('M150,170 C190,190 240,170 266,150', 2)],
   labels: [LB(126,38,40,20,L('Comb'),'r'), LB(84,86,10,100,L('Beak'),'r'), LB(102,124,10,150,L('Wattle'),'r'), LB(200,150,300,50,L('Wing'),'r'), LB(330,120,350,220,L('Tail'),'l'), LB(200,266,260,290,L('Feet'),'l')].map((x) => x) }) },
 { key: 'goat_cow', title: 'A goat', sw: true, sw_title: 'Mbuzi', rx: 'parts of a goat|dairy goat|udder|zero.grazing goat', rx_sw: 'mbuzi', draw: (L) => ({
   layers: [R(110,110,190,70,28), P('M300,126 C320,100 340,100 350,120 C356,150 340,160 320,160 L300,156 Z') + P('M326,102 C330,80 340,70 350,64 C346,86 342,96 340,108 Z', '#fff', 2) + C(338,122,3,'#000',1), O('M130,180 L124,262 M164,180 L168,262 M250,180 L246,262 M284,180 L290,262', 7),
     O('M112,130 C96,120 90,110 96,100', 5) + O('M330,160 C334,176 336,186 334,196', 3)],
   labels: [LB(344,66,380,44,L('Horns'),'l'), LB(340,122,380,110,L('Head'),'l'), LB(200,140,200,40,L('Body'),'r'), LB(100,106,40,70,L('Tail'),'r'), LB(124,250,40,280,L('Legs'),'r')].map((x) => x) }) },
 { key: 'human_body', title: 'The human body (outline)', sw: true, sw_title: 'Mwili wa binadamu', rx: 'parts of the body|body parts|outline of the body', rx_sw: 'sehemu za mwili|viungo vya mwili|mwili wa binadamu', draw: (L) => ({
   layers: [C(200,50,26) + R(190,74,20,16,4), P('M150,96 L250,96 L262,190 L138,190 Z'), O('M150,100 L100,170 L90,220 M250,100 L300,170 L310,220', 14) + O('M170,190 L164,290 M230,190 L236,290', 14)],
   labels: [LB(200,50,330,30,L('Head'),'r'), LB(200,82,330,70,L('Neck'),'r'), LB(200,130,330,120,L('Chest'),'r'), LB(200,180,330,180,L('Stomach'),'r'), LB(100,170,40,160,L('Arm'),'r'), LB(166,260,60,260,L('Leg'),'r')].map((x) => x) }) },
 { key: 'life_cycle_frog_butterfly', title: 'A life cycle', rx: 'life cycle|metamorphosis|complete metamorphosis|larva|pupa|caterpillar|egg stage', draw: (L) => ({
   layers: [C(200,150,100,'none',2.5), E(200,60,24,16) + E(298,110,32,12,'#fff',3,40) + E(298,194,40,16,'#fff',3,-40) + P('M170,264 C140,230 180,228 200,248 C220,228 260,230 230,264 C214,252 186,252 170,264 Z'), ARR(222,62,276,92) + ARR(300,134,300,172) + ARR(266,226,234,252) + ARR(166,252,140,196)],
   labels: [LB(200,60,260,30,L('Egg'),'r'), LB(298,110,330,100,L('Larva (caterpillar)'),'r'), LB(298,194,330,214,L('Pupa'),'r'), LB(200,252,120,288,L('Adult'),'l')].map((x) => x) }) },
]; };
