// Maps, outlines and family trees (Social Studies, Kiswahili, English)
module.exports = (h) => { const { P, O, C, E, R, LN, PG, DASH, T, ARR, LB } = h; return [
 { key: 'kenya_map', title: 'Outline map of Kenya', sw: true, sw_title: 'Ramani ya Kenya', rx: 'map of kenya|outline of kenya|lake victoria|lake turkana|mount kenya|physical features of kenya', rx_sw: 'ramani ya kenya|ziwa victoria|mlima kenya', draw: (L) => {
   // real border and lakes (Natural Earth, public domain; scripts/linedraw/kenya_data.json), towns placed by longitude / latitude
   const KD = require('./kenya_data.json'), X = (lo) => +(100 + (lo - 33.9) * 26).toFixed(1), Y = (la) => +(25 + (5 - la) * 26).toFixed(1);
   const town = (lo, la) => C(X(lo), Y(la), 3.5, '#000'), clip = `<defs><clipPath id="kc"><path d="${KD.outline}"/></clipPath></defs>`;
   const lake = (d) => `<g clip-path="url(#kc)">${P(d, '#d9d9d9', 1.5)}</g>`;
   const tana = O(`M${X(37.4)},${Y(-0.45)} C${X(38.4)},${Y(-0.4)} ${X(39.2)},${Y(-0.9)} ${X(39.6)},${Y(-1.6)} S${X(40.3)},${Y(-2.3)} ${X(40.5)},${Y(-2.5)}`, 2);
   return {
   layers: [clip + P(KD.outline, '#fff', 4), O(`M${X(33.9)},${Y(0)} L${X(41.9)},${Y(0)}`, 1.5) + lake(KD.victoria) + lake(KD.turkana),
     town(36.82, -1.29) + town(39.67, -4.05) + town(34.76, -0.09) + town(36.07, -0.3) + PG(`${X(37.31)},${Y(0.1)} ${X(37.31) + 8},${Y(-0.3)} ${X(37.31) - 8},${Y(-0.3)}`, '#000', 1) + tana],
   labels: [LB(X(36.82), Y(-1.29), 150, 284, L('Nairobi'), 'r'), LB(X(39.67), Y(-4.05), 330, 262, L('Mombasa'), 'r'), LB(X(36.07), Y(-0.3), 30, 190, L('Nakuru'), 'l'), LB(X(34.76), Y(-0.09), 30, 232, L('Kisumu'), 'l'),
     LB(X(34.0), Y(-0.7), 30, 262, L('Lake Victoria'), 'l'), LB(X(36.0), Y(3.5), 40, 40, L('Lake Turkana'), 'l'), LB(X(37.31), Y(0.1), 340, 120, L('Mt Kenya'), 'r'), LB(X(40.9), Y(-3.4), 350, 288, L('Indian Ocean'), 'l'),
     LB(X(39.6), Y(-1.6), 340, 190, L('Tana River'), 'r'), LB(X(34.2), Y(0), 10, 150, L('Equator'), 'r')] }; } },
 { key: 'africa_map', title: 'Outline map of Africa', rx: 'map of africa|outline of africa|continent of africa|sahara desert|nile river|equator|tropic of cancer', draw: (L) => {
   // country borders: Natural Earth (public domain), scripts/linedraw/africa_data.json; Kenya shaded
   const AD = require('./africa_data.json'), X = (lo) => +(60 + (lo + 17.6) * 4).toFixed(1), Y = (la) => +(4 + (37.4 - la) * 4).toFixed(1);
   const nile = `M${X(32.5)},${Y(0.3)} C${X(31.6)},${Y(3)} ${X(31.7)},${Y(5)} ${X(31.6)},${Y(7)} S${X(32.5)},${Y(13)} ${X(32.5)},${Y(15.6)} S${X(34)},${Y(19)} ${X(32.8)},${Y(22)} S${X(32.5)},${Y(26)} ${X(31.3)},${Y(30)} L${X(31)},${Y(31.5)}`;
   return {
   layers: [AD.countries.map((d) => P(d, '#fff', 1)).join('') + P(AD.kenya, '#fff', 1),
     LN(X(-17.6), Y(0), X(51.4), Y(0), 1.5) + DASH(`M${X(-17.6)},${Y(23.4)} L${X(51.4)},${Y(23.4)}`) + DASH(`M${X(-17.6)},${Y(-23.4)} L${X(51.4)},${Y(-23.4)}`),
     P(AD.kenya, '#bbb', 1.5) + E(X(8), Y(23), 62, 20, 'none', 2) + O(nile, 3)],
   labels: [LB(X(8), Y(23), 20, 26, L('Sahara Desert'), 'l'), LB(X(32.3), Y(17), 360, 30, L('River Nile'), 'r'), LB(X(37.9), Y(0.5), 360, 214, L('Kenya'), 'r'), LB(X(-17), Y(0), 6, 150, L('Equator'), 'r'), LB(X(-14), Y(23.4), 6, 60, L('Tropic of Cancer'), 'r'), LB(X(-14), Y(-23.4), 6, 262, L('Tropic of Capricorn'), 'r')] }; } },
 { key: 'compass_rose', title: 'A compass rose', sw: true, sw_title: 'Dira', rx: 'compass rose|compass directions|cardinal points|north.east|north.west|south.east|south.west', rx_sw: 'dira|pande kuu|kaskazini|kusini', draw: (L) => ({
   layers: [C(200,150,100,'none',2.5), PG('200,40 216,134 200,150 184,134', '#000') + PG('200,260 216,166 200,150 184,166', '#fff') + PG('90,150 184,134 200,150 184,166', '#fff') + PG('310,150 216,134 200,150 216,166', '#fff'), PG('130,80 188,138 200,150 162,162', '#fff', 2) + PG('270,80 212,138 200,150 238,162', '#fff', 2) + PG('130,220 188,162 200,150 162,138', '#fff', 2) + PG('270,220 212,162 200,150 238,138', '#fff', 2)],
   labels: [T(200,34,L('N'),'middle',20), T(200,288,L('S'),'middle',20), T(332,156,L('E'),'start',20), T(66,156,L('W'),'end',20), T(278,66,L('NE'),'start',16), T(122,66,L('NW'),'end',16), T(278,242,L('SE'),'start',16), T(122,242,L('SW'),'end',16)] }) },
 { key: 'contour_map', title: 'A contour map of a hill', rx: 'contour|contour lines|contour interval|spot height|relief of the land|steep slope|gentle slope', draw: (L) => ({
   layers: [O('M60,150 C60,50 190,30 270,60 C340,86 350,200 280,240 C200,284 60,250 60,150 Z', 3), O('M104,150 C104,80 190,70 250,90 C300,106 304,190 258,214 C200,240 104,222 104,150 Z', 3), O('M160,146 C160,114 210,108 236,124 C260,142 250,180 214,190 C176,196 160,176 160,146 Z', 3) + C(206,150,4,'#000')],
   labels: [T(70,60,'100 m','start',13), T(116,86,'200 m','start',13), T(168,128,'300 m','start',13), LB(206,150,330,260,L('Summit (spot height)'),'l'.replace('l','r')), LB(82,100,10,40,L('Gentle slope (lines far apart)'),'r'), LB(278,170,340,280,L('Steep slope (lines close together)'),'l'.replace('l','r'))].map((x) => x) }) },
 { key: 'family_tree', title: 'A family tree', sw: true, sw_title: 'Mti wa ukoo', rx: 'family tree|extended family|nuclear family', rx_sw: 'mti wa ukoo|ukoo|familia|jamaa', draw: (L) => ({
   // generations go down the page: grandparents, then their children (father, aunt, uncle), then the grandchildren. Me and my brother are on one row (siblings),
   // joined by a sibling bar under Father; Cousin (the uncle's child) is on the same row as me.
   layers: [R(70,24,100,30,6) + R(230,24,100,30,6) + LN(170,39,230,39,2), LN(200,39,200,70,2) + LN(90,70,310,70,2) + LN(90,70,90,96,2) + LN(200,70,200,96,2) + LN(310,70,310,96,2) + R(40,96,100,30,6) + R(150,96,100,30,6) + R(260,96,100,30,6), LN(90,126,90,150,2) + LN(40,150,150,150,2) + LN(40,150,40,174,2) + LN(150,150,150,174,2) + R(-5,174,90,30,6) + R(105,174,90,30,6) + LN(310,126,310,174,2) + R(260,174,100,30,6)],
   labels: [T(120,44,L('Grandfather'),'middle',14), T(280,44,L('Grandmother'),'middle',14), T(90,116,L('Father'),'middle',14), T(200,116,L('Aunt'),'middle',14), T(310,116,L('Uncle'),'middle',14), T(40,194,L('Me'),'middle',14), T(150,194,L('Brother'),'middle',14), T(310,194,L('Cousin'),'middle',14)] }) },
 { key: 'earth_layers', title: 'Layers of the Earth', rx: 'layers of the earth|crust|mantle|inner core|outer core|structure of the earth', draw: (L) => ({
   layers: [C(200,150,120), C(200,150,96,'#fff',2.5), C(200,150,56,'#fff',2.5), C(200,150,24,'#fff',2.5)],
   labels: [LB(200,36,300,20,L('Crust'),'r'), LB(200,66,300,50,L('Mantle'),'r'), LB(200,110,300,100,L('Outer core'),'r'), LB(200,150,300,150,L('Inner core'),'r')].map((x) => x) }) },
 { key: 'soil_layers', title: 'Soil profile (horizons)', rx: 'soil profile|topsoil|subsoil|bedrock|horizon|soil layers|humus', draw: (L) => ({
   layers: [R(60,40,280,50,0) + [0,1,2,3,4,5].map((i) => C(90 + i * 44,64 + (i % 2) * 12,4,'#000',1)).join(''), R(60,90,280,60,0) + DASH('M60,120 L340,120'), R(60,150,280,60,0) + [0,1,2,3].map((i) => E(100 + i * 70,180,16,10,'#fff',2)).join(''), R(60,210,280,60,0) + [0,1,2,3,4].map((i) => LN(70 + i * 60,214,100 + i * 60,264,1.5)).join('')],
   labels: [LB(340,64,350,40,L('Topsoil (humus)'),'r'), LB(340,120,350,100,L('Subsoil'),'r'), LB(340,180,350,168,L('Weathered rock'),'r'), LB(340,240,350,250,L('Bedrock'),'r')].map((x) => x) }) },
 { key: 'water_cycle_bw', title: 'The water cycle', rx: 'water cycle|evaporation|condensation|precipitation|surface run.off|transpiration', draw: (L) => ({
   layers: [PG('20,230 120,170 200,200 280,150 380,230','#fff',3) + O('M20,260 L380,260 M20,270 L380,270', 1.5), E(270,50,50,22) + E(300,56,40,18) + E(240,58,40,16), C(70,50,20) + [0,1,2,3,4,5,6,7].map((i) => LN(70 + 28 * Math.cos(i * Math.PI / 4),50 + 28 * Math.sin(i * Math.PI / 4),70 + 38 * Math.cos(i * Math.PI / 4),50 + 38 * Math.sin(i * Math.PI / 4),3)).join(''),
     ARR(120,250,120,120) + ARR(270,76,270,120) + ARR(240,160,200,196) + ARR(330,100,350,176,0) + ARR(110,120,200,80)],
   labels: [LB(120,190,10,250,L('Evaporation'),'r'), LB(150,90,10,100,L('Condensation'),'r'), LB(270,100,330,80,L('Precipitation (rain)'),'r'), LB(240,190,330,210,L('Surface run-off'),'r'), LB(70,50,30,20,L('Sun'),'r'), LB(200,266,150,290,L('Sea / lake'),'r')].map((x) => x) }) },
]; };
