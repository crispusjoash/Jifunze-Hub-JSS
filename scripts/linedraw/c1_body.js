// Human body: organs and systems
module.exports = (h) => { const { P, O, C, E, R, LN, PG, DASH, T, ARR, LB } = h; return [
 { key: 'heart', title: 'The human heart', rx: 'human heart|the heart (has|is|pumps|beats)|four chambers|atrium|atria|ventricle|aorta|vena cava', draw: (L) => ({
   layers: [P('M152,100 C150,72 190,64 203,88 C218,64 262,70 262,104 C268,172 236,228 205,252 C170,236 140,172 152,100 Z'), O('M203,90 L205,246', 3.5) + O('M152,152 Q205,166 262,150'),
     P('M168,92 L168,38 L190,38 L190,88 Z') + P('M222,88 C222,34 280,28 288,62 L270,66 C264,52 244,54 242,90 Z') + P('M236,100 L236,62 L218,62 L218,96 Z', '#fff', 2) + P('M248,150 C262,156 288,150 298,132 L286,122 C280,134 262,138 250,134 Z', '#fff', 2)],
   labels: [LB(180,125,96,110,L('Right atrium'),'l'), LB(240,125,300,108,L('Left atrium'),'r'), LB(180,200,96,200,L('Right ventricle'),'l'), LB(236,200,306,214,L('Left ventricle'),'r'), LB(180,38,96,40,L('Vena cava'),'l'), LB(272,40,320,40,L('Aorta'),'r'), LB(205,170,205,282,L('Septum'),'m'.replace('m','r')) ] }) },
 { key: 'lungs', title: 'The lungs and breathing system', rx: 'lungs|windpipe|trachea|bronch|alveol|diaphragm|breathing system', draw: (L) => ({
   layers: [R(188,30,24,86,8) + LN(194,44,194,110,1.5) + LN(206,44,206,110,1.5), P('M200,116 L152,160 M200,116 L248,160', '#fff', 7), P('M170,104 C120,100 92,170 102,230 C108,264 160,264 178,236 C190,200 188,140 170,104 Z') + P('M230,104 C280,100 308,170 298,230 C292,264 240,264 222,236 C210,200 212,140 230,104 Z'),
     O('M120,276 Q200,236 280,276', 4) + E(130,200,12,12,'#fff',2) + E(160,214,10,10,'#fff',2) + E(270,200,12,12,'#fff',2) + E(240,214,10,10,'#fff',2)],
   labels: [LB(200,50,300,30,L('Trachea (windpipe)'),'r'), LB(160,150,86,128,L('Bronchus'),'l'), LB(130,200,70,182,L('Lung'),'l'), LB(215,262,320,274,L('Diaphragm'),'r'), LB(268,200,330,200,L('Bronchioles'),'r')].map((x) => x) }) },
 { key: 'kidney', title: 'The kidney (section)', rx: 'kidney|nephron|ureter|renal', draw: (L) => ({
   layers: [P('M200,50 C120,50 90,120 120,180 C140,222 190,240 215,214 C200,190 200,160 222,136 C250,104 280,86 262,66 C250,52 226,50 200,50 Z'), O('M118,120 C160,100 200,110 238,92 M126,190 C160,170 180,200 206,206') + P('M205,138 C190,150 190,176 206,184 C220,170 224,150 205,138 Z'),
     P('M214,214 L222,258 L232,258 L226,210 Z') + P('M232,120 L292,104 L298,118 L240,140 Z') + P('M222,150 L286,160 L284,176 L216,164 Z')],
   labels: [LB(130,100,60,70,L('Cortex'),'l'), LB(150,170,60,170,L('Medulla'),'l'), LB(205,160,280,226,L('Renal pelvis'),'r'), LB(224,250,290,262,L('Ureter'),'r'), LB(280,112,330,90,L('Renal artery'),'r'), LB(266,166,330,174,L('Renal vein'),'r')] }) },
 { key: 'digestive', title: 'The human digestive system', rx: 'digestive system|alimentary canal|oesophagus|small intestine|large intestine|gullet', draw: (L) => ({
   layers: [P('M174,36 Q200,16 226,36 Q222,56 200,60 Q178,56 174,36 Z') + O('M200,60 C198,77 202,90 204,106', 7),
     P('M204,103 C229,102 239,117 231,134 C223,150 242,153 232,170 C221,190 190,184 184,166 C177,148 189,137 189,124 C189,112 195,105 204,103 Z') + P('M116,105 C136,91 164,94 187,105 L184,129 C164,141 135,138 116,124 Q109,116 116,105 Z'),
     O('M164,189 C152,189 151,198 151,209 L151,232 Q151,245 165,245 L235,245 Q249,245 249,232 L249,203 Q249,190 236,190', 12) +
     O('M169,195 C215,191 216,203 177,205 C157,207 163,216 195,216 C232,216 232,226 193,228 C166,229 169,237 226,235', 5) + O('M200,245 L200,280', 8)],
   labels: [LB(200,36,100,30,L('Mouth'),'l'), LB(200,82,100,78,L('Oesophagus'),'l'), LB(190,148,100,142,L('Stomach'),'l'), LB(145,115,330,102,L('Liver'),'r'), LB(195,218,100,230,L('Small intestine'),'l'), LB(249,207,340,198,L('Large intestine'),'r'), LB(200,280,100,284,L('Anus'),'l')] }) },
 { key: 'brain', title: 'The human brain (side view)', rx: 'cerebrum|cerebellum|brain stem|medulla oblongata|parts of the brain|human brain', draw: (L) => ({
   layers: [P('M120,150 C100,70 170,30 240,44 C310,56 330,120 300,160 C280,176 250,170 232,176 L120,176 C110,170 118,160 120,150 Z'), O('M170,60 C160,100 190,110 176,150 M230,50 C220,90 250,100 240,150 M280,72 C270,100 296,112 286,150', 2.5),
     P('M232,176 C260,172 300,176 294,204 C286,224 250,226 236,206 Z') + O('M246,184 C268,184 284,186 288,196 M244,196 C262,198 274,200 280,208', 2),
     P('M190,176 L216,176 L230,262 L200,262 Z') + P('M214,206 L236,206 L250,284 L226,284 Z', '#fff')],
   labels: [LB(190,70,90,50,L('Cerebrum'),'l'), LB(272,204,330,240,L('Cerebellum'),'r'), LB(205,230,90,240,L('Brain stem'),'l'), LB(240,268,330,284,L('Spinal cord'),'r')] }) },
 { key: 'eye', title: 'The human eye', rx: 'human eye|structure of the eye|parts of the eye|retina|iris|pupil|cornea', draw: (L) => ({
   layers: [C(180,150,92), P('M88,150 Q60,150 60,150') + O('M96,118 Q60,150 96,182', 4), E(122,150,26,44,'#fff') + C(104,150,14,'#fff') + PG('104,106 104,194 112,150', '#fff', 1), P('M170,66 Q220,150 170,234', '#fff', 0) + O('M232,142 C250,142 280,146 306,150 L306,162 C280,160 250,160 232,160', 4)],
   labels: [LB(78,150,60,70,L('Cornea'),'l'), LB(122,120,90,36,L('Iris'),'l'), LB(104,150,40,150,L('Pupil'),'l'), LB(130,150,100,262,L('Lens'),'l'), LB(256,150,330,100,L('Retina'),'r'), LB(300,152,330,220,L('Optic nerve'),'r'), LB(150,70,180,22,L('Sclera'),'r')] }) },
 { key: 'ear', title: 'The human ear', rx: 'human ear|ear drum|eardrum|cochlea|pinna|semicircular|ossicles|auditory', draw: (L) => ({
   layers: [P('M70,100 C40,60 80,30 100,60 C110,76 104,96 96,104 C108,120 100,150 84,150 C60,140 60,120 70,100 Z'), P('M100,110 L190,116 L190,134 L100,134 Z', '#fff', 3) + O('M190,108 L190,142', 5),
     C(212,126,6,'#fff') + C(226,126,6,'#fff') + C(240,126,6,'#fff'), E(290,170,30,24) + O('M268,160 C280,150 300,150 312,162 M270,176 C284,168 298,168 308,178', 2) + O('M250,100 C240,60 280,40 290,70 M262,100 C262,70 300,56 304,80 M276,106 C280,84 316,78 318,100', 4) + O('M240,150 L254,236 Q258,258 276,250', 6)],
   labels: [LB(70,70,40,36,L('Pinna'),'l'), LB(140,125,96,230,L('Ear canal'),'l'), LB(190,125,140,262,L('Eardrum'),'l'), LB(226,126,230,50,L('Ossicles'),'m'.replace('m','r')), LB(290,172,330,214,L('Cochlea'),'r'), LB(290,60,330,40,L('Semicircular canals'),'r'), LB(255,226,330,250,L('Eustachian tube'),'r')] }) },
 { key: 'skin', title: 'A section of the skin', rx: 'layers of the skin|epidermis|dermis|sweat gland|hair follicle|skin has', draw: (L) => ({
   layers: [R(60,70,280,34,0) + O('M60,86 L340,86', 1.5), R(60,104,280,70,0) + O('M96,104 Q110,120 124,104 M200,104 Q214,120 228,104', 2), R(60,174,280,70,0),
     P('M190,30 L194,70 M190,70 Q200,160 206,168') + O('M186,22 L194,86', 3) + E(206,200,16,10) + O('M206,190 Q214,150 224,104', 2) + C(280,200,9) + O('M280,191 Q276,150 290,104', 2) + O('M130,174 L130,110', 2)],
   labels: [LB(100,80,40,60,L('Epidermis'),'l'), LB(100,140,40,150,L('Dermis'),'l'), LB(100,214,40,262,L('Fat layer'),'l'), LB(190,40,230,26,L('Hair'),'r'), LB(206,200,330,184,L('Sweat gland'),'r'), LB(280,200,340,222,L('Blood vessel'),'r'), LB(130,126,130,282,L('Nerve ending'),'r'.replace('r','m').replace('m','r'))] }) },
 { key: 'tooth', title: 'A section of a tooth', rx: 'enamel|dentine|pulp cavity|tooth structure|crown of the tooth|parts of a tooth|molar|incisor', draw: (L) => ({
   layers: [P('M130,40 C130,16 270,16 270,40 C280,90 260,110 250,130 C250,190 236,252 222,252 C212,252 208,210 200,180 C192,210 188,252 178,252 C164,252 150,190 150,130 C140,110 120,90 130,40 Z'), O('M134,92 C170,106 230,106 266,92 M150,130 L250,130'),
     P('M178,112 C176,150 190,170 200,190 C210,170 224,150 222,112 C210,104 190,104 178,112 Z', '#fff', 2) + O('M196,190 L192,240 M204,190 L210,240', 2), O('M110,128 C140,140 160,118 200,118 C240,118 260,140 290,128', 6)],
   labels: [LB(200,30,300,26,L('Crown'),'r'), LB(136,64,60,60,L('Enamel'),'l'), LB(230,100,330,90,L('Dentine'),'r'), LB(200,150,330,150,L('Pulp cavity'),'r'), LB(172,236,70,236,L('Root'),'l'), LB(120,130,50,130,L('Gum'),'l')] }) },
 { key: 'skeleton', title: 'The human skeleton', rx: 'human skeleton|the skeleton|skull|rib cage|backbone|vertebra|femur|humerus|pelvis', draw: (L) => ({
   layers: [E(200,38,24,28) + R(188,66,24,10,2), O('M200,76 L200,170', 8) + O('M160,90 Q200,70 240,90', 5) + O('M200,92 C150,92 156,150 200,150 C244,150 250,92 200,92', 3),
     E(200,176,34,16) + O('M166,180 L150,260 M234,180 L250,260 M150,260 L146,296 M250,260 L254,296', 8), O('M162,90 L120,150 L106,200 M238,90 L280,150 L294,200', 8) + C(106,206,8) + C(294,206,8)],
   labels: [LB(212,34,300,28,L('Skull'),'r'), LB(200,120,320,80,L('Rib cage'),'r'), LB(200,130,90,100,L('Backbone'),'l'), LB(200,176,330,176,L('Pelvis'),'r'), LB(150,225,80,230,L('Femur'),'l'), LB(120,150,60,140,L('Humerus'),'l'), LB(250,262,320,262,L('Tibia'),'r')] }) },
 { key: 'joints', title: 'Ball and socket joint and hinge joint', rx: 'ball and socket|hinge joint|types of joints|synovial|pivot joint', draw: (L) => ({
   layers: [P('M40,100 C40,60 120,60 120,100 L120,130 L40,130 Z') + C(80,162,28) + R(62,186,36,90,8), P('M240,60 L284,60 L284,160 L240,160 Z') + P('M240,160 L284,160 L284,260 L240,260 Z'),
     O('M262,160 L262,180', 1) + DASH('M200,160 Q196,200 238,214') + ARR(250,172,300,190, 2)],
   labels: [LB(80,176,10,214,L('Ball'),'r'), LB(60,100,10,68,L('Socket'),'r'), LB(80,150,150,230,L('Ball and socket joint'),'r'), LB(262,160,330,130,L('Hinge joint'),'r')] }) },
 { key: 'female_repro', title: 'The female reproductive system', rx: 'female reproductive|ovary|ovaries|uterus|womb|oviduct|fallopian|cervix', draw: (L) => ({
   layers: [P('M164,78 C163,55 181,45 200,46 C219,45 237,55 236,78 C236,111 228,146 215,166 Q208,175 200,177 Q192,175 185,166 C172,146 164,111 164,78 Z'),
     O('M164,74 C144,75 131,65 120,54 C108,42 93,42 84,51 M236,74 C256,75 269,65 280,54 C292,42 307,42 316,51', 5) +
       E(80,52,15,19) + E(320,52,15,19) + O('M91,45 Q101,52 94,62 M309,45 Q299,52 306,62', 2.5),
     O('M187,88 C181,117 187,147 200,159 C213,147 219,117 213,88', 3.5) + R(191,176,18,29,5) + O('M200,177 L200,246', 1.5)],
   labels: [LB(200,101,330,110,L('Uterus (womb)'),'r'), LB(80,52,26,104,L('Ovary'),'r'), LB(125,59,44,20,L('Oviduct'),'r'), LB(200,178,330,174,L('Cervix'),'r'), LB(200,230,330,238,L('Vagina'),'r')] }) },
 { key: 'male_repro', title: 'The male reproductive system', rx: 'male reproductive|testis|testes|scrotum|sperm duct|prostate|penis|urethra', draw: (L) => ({
   layers: [C(200,70,26) + O('M200,96 L200,150', 8), R(184,150,32,90,12) + E(150,224,22,30) + E(250,224,22,30), O('M170,80 C150,120 148,190 150,200 M230,80 C250,120 252,190 250,200', 4) + E(200,128,18,12)],
   labels: [LB(200,70,300,48,L('Bladder'),'r'), LB(200,128,320,120,L('Prostate gland'),'r'), LB(250,224,330,216,L('Testis'),'r'), LB(150,130,70,130,L('Sperm duct'),'l'), LB(200,200,320,186,L('Urethra'),'r'), LB(150,250,70,270,L('Scrotum'),'l')] }) },
 { key: 'blood_vessels', title: 'Artery, vein and capillary', rx: 'artery|arteries|capillar|veins|blood vessels', draw: (L) => ({
   layers: [R(40,40,230,50,0) + R(56,48,198,34,0) + LN(56,65,254,65,1), R(40,120,230,50,0) + R(48,130,214,30,0), R(130,214,140,24,12) + O('M40,226 L130,226', 3)],
   labels: [LB(270,64,290,64,L('Artery: thick muscular wall'),'r'), LB(270,145,290,145,L('Vein: thin wall, valves'),'r'), LB(270,226,290,226,L('Capillary: one cell thick'),'r')] }) },
]; };
