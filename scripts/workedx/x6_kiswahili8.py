"""Mifano ya kielelezo (swali, hatua, jibu sahihi) kwa Kiswahili Darasa la 8. Kila kitu kimeandikwa kwa Kiswahili."""
K = 'grade8/kiswahili'
WORKED = {}

WORKED[(K, '1-1', 4)] = [
 ('Jaza nafasi kwa kiwakilishi cha nafsi: "___ ninasoma kitabu."', [('Tazama kiambishi cha nafsi katika kitenzi: ni-', 'ni- inaonyesha nafsi ya kwanza umoja.'), ('Kiwakilishi cha nafsi ya kwanza umoja ni "mimi"', 'Nafsi ya kwanza.'), ('Andika sentensi kamili', 'Mimi ninasoma kitabu.')], 'Mimi ninasoma kitabu.'),
 ('Chagua kionyeshi sahihi: "___ (karibu) mtoto anacheza."', [('Mtoto ni jina la ngeli ya A-WA', 'Tafuta ngeli kwanza.'), ('Kitu kiko karibu, kwa hivyo tunatumia "huyu"', 'Huyu = karibu; huyo = mbali kidogo; yule = mbali.'), ('Andika sentensi', 'Huyu mtoto anacheza.')], 'Huyu mtoto anacheza.'),
 ('Andika sentensi hii katika wingi: "Yule mwalimu ni mkarimu."', [('Badilisha "mwalimu" kuwa "walimu"', 'Wingi wa ngeli ya A-WA.'), ('Badilisha "yule" kuwa "wale"', 'Kionyeshi cha wingi.'), ('Badilisha "ni mkarimu" kuwa "ni wakarimu"', 'Kivumishi kinakubaliana na nomino.')], 'Wale walimu ni wakarimu.')]
WORKED[(K, '2-1', 3)] = [
 ('Onyesha mpangilio wa barua ya kirafiki kutoka kwa Achieng kwenda kwa rafiki yake Kamau.', [('Anwani yako na tarehe huandikwa juu upande wa kulia', 'Mfano: S.L.P. 25, Kisumu; 12 Mei 2025.'), ('Salamu: "Mpendwa Kamau,"', 'Anza kwa jina la rafiki.'), ('Mwili wa barua: hali yako, kisha habari kuu kwa aya fupi', 'Tumia lugha ya kirafiki.'), ('Hitimisho: "Rafiki yako, Achieng"', 'Maliza kwa jina lako.')], 'Anwani na tarehe; salamu; mwili; hitimisho na jina'),
 ('Andika aya ya kwanza ya barua ya kumshukuru rafiki aliyekutumia zawadi.', [('Salimia na uulize hali', 'Natumaini u buheri wa afya.'), ('Eleza kusudi la barua', 'Ninakuandikia kukushukuru kwa zawadi yako.'), ('Eleza ulivyoifurahia', 'Kitabu ulichonitumia kimenifurahisha sana.')], 'Natumaini u buheri wa afya. Ninakuandikia kukushukuru kwa zawadi yako. Kitabu ulichonitumia kimenifurahisha sana.'),
 ('Sahihisha mwisho wa barua: "wako mwaminifu, mercy".', [('Barua ya kirafiki haitumii "wako mwaminifu"', 'Hiyo ni ya barua rasmi.'), ('Tumia "Rafiki yako"', 'Hitimisho la kirafiki.'), ('Anza majina kwa herufi kubwa', 'Mercy')], 'Rafiki yako, Mercy')]
WORKED[(K, '4-1', 4)] = [
 ('Tunga sentensi katika hali ya mazoea: "Yeye hupanda miti kila mwaka."', [('Hali ya mazoea hutumia kiambishi "hu-"', 'Inaonyesha jambo la kila wakati.'), ('Kitenzi: hu- + panda = hupanda', 'Hakina kiambishi cha nafsi.'), ('Weka kielezi cha wakati', 'kila mwaka')], 'Yeye hupanda miti kila mwaka.'),
 ('Badilisha kuwa hali timilifu: "Alipanda miti."', [('Hali timilifu hutumia kiambishi "-me-"', 'Inaonyesha jambo lililokamilika.'), ('a- + me- + panda = amepanda', 'Nafsi ya tatu umoja.'), ('Andika', 'Amepanda miti.')], 'Amepanda miti.'),
 ('Tofautisha: "Mimi hufagia" na "Nimefagia".', [('"Hufagia" ni hali ya mazoea', 'Hufanya mara kwa mara.'), ('"Nimefagia" ni hali timilifu', 'Kazi imekwisha.'), ('Maana', 'Mimi hufagia kila siku; nimefagia uwanja sasa hivi.')], 'Mazoea ni kila wakati; timilifu ni jambo lililokwisha.')]
WORKED[(K, '5-1', 4)] = [
 ('Andika katika wakati uliopita hali timilifu: "Nimeosha nguo."', [('Wakati uliopita hali timilifu hutumia "-likuwa" na "-me-"', 'Kielelezo: ni- + likuwa + ni- + me- + osha.'), ('Nilikuwa nimeosha', 'Nafsi ya kwanza umoja.'), ('Tunga sentensi', 'Nilikuwa nimeosha nguo kabla mvua haijanyesha.')], 'Nilikuwa nimeosha nguo.'),
 ('Badilisha kuwa wingi: "Alikuwa amelala."', [('a- (yeye) hubadilika kuwa wa- (wao)', 'Wingi wa nafsi ya tatu.'), ('Walikuwa wamelala', 'Badilisha viambishi vyote viwili.'), ('Andika', 'Walikuwa wamelala.')], 'Walikuwa wamelala.'),
 ('Tunga sentensi ya wakati uliopita hali timilifu kuhusu kazi ya nyumbani.', [('Chagua mtendaji na kitenzi', 'mimi + kamilisha'), ('Tumia "nilikuwa nimekamilisha"', 'Hali timilifu ya zamani.'), ('Ongeza wakati wa tukio lingine', 'mwalimu alipoingia')], 'Nilikuwa nimekamilisha kazi ya nyumbani mwalimu alipoingia.')]
WORKED[(K, '8-1', 4)] = [
 ('Weka katika wingi: "Simu hii imeharibika." (ngeli ya I-ZI)', [('"Simu" haibadiliki katika wingi', 'Nomino za I-ZI hubaki vilevile.'), ('"hii" inakuwa "hizi"', 'Kionyeshi cha wingi.'), ('"imeharibika" inakuwa "zimeharibika"', 'Kiambishi i- kinakuwa zi-.')], 'Simu hizi zimeharibika.'),
 ('Weka katika wingi: "Meza ile ni kubwa."', [('"Meza" haibadiliki', 'I-ZI.'), ('"ile" inakuwa "zile"', 'Kionyeshi.'), ('"ni kubwa" haibadiliki', 'Kivumishi cha kubwa hakibadiliki katika ngeli hii.')], 'Meza zile ni kubwa.'),
 ('Tunga sentensi mbili za ngeli ya I-ZI, moja ya umoja na moja ya wingi.', [('Chagua nomino: barabara', 'Ni ya I-ZI.'), ('Umoja', 'Barabara hii ni pana.'), ('Wingi', 'Barabara hizi ni pana.')], 'Barabara hii ni pana. Barabara hizi ni pana.')]
WORKED[(K, '9-1', 4)] = [
 ('Kamilisha kwa ngeli ya U-U: "Uji ___ ni mtamu." (huu / huyu / hiki)', [('"Uji" ni nomino ya ngeli ya U-U', 'Inaanza kwa u-.'), ('Kionyeshi cha U-U ni "huu"', 'Ngeli ya U-U hutumia huu.'), ('Andika', 'Uji huu ni mtamu.')], 'Uji huu ni mtamu.'),
 ('Weka katika wingi (U-YA): "Ugonjwa huu ni hatari."', [('Wingi wa "ugonjwa" ni "magonjwa"', 'U-YA: wingi huanza kwa ma-.'), ('"huu" inakuwa "haya"', 'Kionyeshi cha wingi cha YA-YA.'), ('"ni hatari" hubaki', 'Kivumishi hakibadiliki.')], 'Magonjwa haya ni hatari.'),
 ('Tofautisha "upendo" na "ugonjwa" kwa ngeli.', [('"Upendo" ni U-U (hauna wingi)', 'Nomino ya dhana.'), ('"Ugonjwa" ni U-YA (wingi: magonjwa)', 'Una wingi.'), ('Tunga sentensi', 'Upendo ni muhimu. Magonjwa mengine yanaweza kuzuilika.')], 'Upendo ni U-U; ugonjwa ni U-YA')]
WORKED[(K, '13-1', 4)] = [
 ('Kanusha: "Yeye hupika." (hali ya mazoea)', [('Hali ya mazoea hukanushwa kwa kuondoa "hu-"', 'Tumia kiambishi cha nafsi cha kukanusha.'), ('ha- + pik- + i', 'Mwisho wa neno hubadilika kuwa -i.'), ('Andika', 'Yeye hapiki.')], 'Yeye hapiki.'),
 ('Kanusha: "Amepika." (hali timilifu)', [('Kanusho la -me- ni "-ja-"', 'Hali timilifu.'), ('ha- + ja- + pika', 'Kiambishi cha kukanusha na -ja-.'), ('Andika', 'Hajapika.')], 'Hajapika.'),
 ('Kanusha: "Wao huimba." na "Wamerudi."', [('"Huimba" → "Hawaimbi"', 'Hu- hutoka, nafsi ya wingi ni hawa-; -ba inakuwa -bi.'), ('"Wamerudi" → "Hawajarudi"', 'ha- + wa- + ja-.'), ('Weka pamoja', 'Hawaimbi. Hawajarudi.')], 'Hawaimbi; hawajarudi.')]
WORKED[(K, '14-1', 4)] = [
 ('Unda umbo la udogo wa "kitabu".', [('Kitabu ni ngeli ya KI-VI', 'Tafuta ngeli.'), ('Udogo hutumia "ki-" au "kiji-"', 'kijitabu'), ('Wingi', 'vijitabu')], 'kijitabu (wingi: vijitabu)'),
 ('Unda udogo wa "nyumba" na "mtoto".', [('nyumba → kijumba', 'ki- + jumba.'), ('mtoto → kitoto', 'ki- + toto.'), ('Tunga sentensi', 'Kijumba kile ni cha mvuvi. Kitoto kinacheza.')], 'kijumba na kitoto'),
 ('Andika katika udogo: "Kitabu kikubwa kiko mezani."', [('kitabu kikubwa → kijitabu kidogo', 'Nomino na kivumishi vyote vinabadilika.'), ('kiko mezani hubaki', 'Hakuna mabadiliko.'), ('Andika', 'Kijitabu kidogo kiko mezani.')], 'Kijitabu kidogo kiko mezani.')]
WORKED[(K, '15-1', 4)] = [
 ('Geuza usemi halisi kuwa usemi wa taarifa: Mwalimu alisema, "Someni vizuri."', [('Ondoa alama za usemi', 'Nukuu na koma.'), ('Tumia "kwamba" na kitenzi cha shurutisho', 'tusome'), ('Badilisha nafsi: "ninyi" inakuwa "sisi"', 'Mwalimu aliongea na wanafunzi.')], 'Mwalimu alisema kwamba tusome vizuri.'),
 ('Geuza: Alisema, "Nitakuja kesho."', [('Ondoa nukuu', 'Usemi wa taarifa.'), ('"Nitakuja" → "angekuja"', 'Wakati hubadilika.'), ('"kesho" → "siku iliyofuata" hutumika pia', 'Ikiwa inaeleweka, "kesho" hubaki.')], 'Alisema kwamba angekuja kesho.'),
 ('Geuza swali: Mwalimu aliuliza, "Nani amemaliza?"', [('Ondoa alama ya kuuliza na nukuu', 'Swali linakuwa taarifa.'), ('Tumia "nani"', 'Neno la swali hubaki.'), ('"amemaliza" → "alikuwa amemaliza"', 'Wakati uliopita hali timilifu.')], 'Mwalimu aliuliza nani alikuwa amemaliza.')]
