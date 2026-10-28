"""Writes art/pic-plan-g8.json: which pictures go on every topic of every Grade 8 module (non-maths subjects, not Creative Arts and Sports).
Line format:  <sub> <module id> | pictures for topic 1 | pictures for topic 2 | ...   (picture keys are art/web/cut/x_<key>.png)
New pictures are drawn by scripts/svg-pics-g8.js; the older ones come from art/pic-plan.json.  Usage: python scripts/make-plan-g8.py ; python scripts/apply-pics.py 8"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
BASE = json.load(open(os.path.join(R, 'art', 'pic-plan.json'), encoding='utf-8'))['pics']
# key: (English label, Kiswahili label)
NEW = {
 'bubble': ('Conversation', 'Mazungumzo'), 'ear': ('Listening', 'Kusikiliza'), 'magnifier': ('Magnifying glass', 'Kioo cha kukuzia'), 'pencil': ('Pencil', 'Penseli'), 'notebook': ('Exercise book', 'Daftari'),
 'scroll': ('Poem', 'Shairi'), 'note': ('Music note', 'Noti ya muziki'), 'tree': ('Tree', 'Mti'), 'mouth': ('Speaking', 'Kuzungumza'), 'abc': ('Letters', 'Herufi'), 'chain': ('Link', 'Kiunganishi'),
 'updown': ('Opposites', 'Vinyume'), 'checklist': ('Checklist', 'Orodha'), 'qmark': ('Question', 'Swali'), 'podium': ('Speaker at a podium', 'Mzungumzaji jukwaani'), 'mappin': ('Place on a map', 'Mahali kwenye ramani'),
 'poster': ('Notice board', 'Ubao wa matangazo'), 'eye': ('Observing', 'Kutazama'), 'suitcase': ('Suitcase', 'Sanduku la safari'), 'newspaper': ('Newspaper', 'Gazeti'), 'tv': ('Television', 'Televisheni'),
 'flock': ('Flock of birds', 'Kundi la ndege'), 'punct': ('Punctuation marks', 'Alama za uandishi'), 'runner': ('Person running', 'Mtu anayekimbia'), 'box': ('Ball above a box', 'Mpira juu ya sanduku'),
 'people': ('A group of people', 'Kikundi cha watu'), 'family': ('A family', 'Familia'), 'hands': ('Helping hands', 'Mikono ya kusaidiana'), 'heart': ('Heart', 'Moyo'), 'star': ('Star', 'Nyota'), 'sun': ('Sun', 'Jua'),
 'raincloud': ('Rain cloud', 'Wingu la mvua'), 'mountain': ('Mountain', 'Mlima'), 'river': ('River', 'Mto'), 'house': ('House', 'Nyumba'), 'school': ('School', 'Shule'), 'calendar': ('Calendar', 'Kalenda'),
 'piggybank': ('Piggy bank', 'Kibubu'), 'shop': ('Shop', 'Duka'), 'shield': ('Shield', 'Ngao'), 'lock': ('Padlock', 'Kufuli'), 'fireext': ('Fire extinguisher', 'Kizima moto'), 'flame': ('Flame', 'Moto'),
 'monitor': ('Monitor', 'Kifuatilizi'), 'keyboard': ('Keyboard', 'Kibodi'), 'mouse': ('Mouse', 'Kipanya'), 'printer': ('Printer', 'Printa'), 'cpu': ('Computer unit', 'Kitengo cha kompyuta'),
 'blocks': ('Coding blocks', 'Vizuizi vya programu'), 'plywood': ('Plywood layers', 'Mbao zilizobanwa'), 'tiles': ('Ceramic tiles', 'Vigae'), 'saw': ('Saw', 'Msumeno'), 'knife': ('Knife', 'Kisu'),
 'chisel': ('Chisels', 'Patasi'), 'ledger': ('Ledger book', 'Daftari la hesabu'), 'ruler': ('Ruler', 'Rula'), 'soil': ('Soil layers', 'Tabaka za udongo'), 'terrace': ('Terraces', 'Matuta ya ngazi'),
 'poultry': ('Poultry house', 'Banda la kuku'), 'insect': ('Insect pest', 'Mdudu mharibifu'), 'spray': ('Spray bottle', 'Chupa ya kunyunyizia'), 'milk': ('Milk', 'Maziwa'), 'meat': ('Meat', 'Nyama'),
 'plate': ('Balanced plate', 'Mlo kamili'), 'kitchen': ('Kitchen sink', 'Sinki ya jikoni'), 'trough': ('Animal waterer', 'Chombo cha maji ya wanyama'), 'atom': ('Atom', 'Atomu'), 'periodic': ('Periodic table', 'Jedwali la elementi'),
 'states': ('Solid, liquid and gas', 'Kigumu, kimiminika na gesi'), 'cell': ('Cell', 'Seli'), 'battery': ('Battery', 'Betri'), 'dam': ('Dam', 'Bwawa'), 'syringe': ('Syringe', 'Sindano ya sirinji'),
 'kaaba': ('The Kaaba', 'Al-Kaaba'), 'prayermat': ('Prayer mat', 'Mkeka wa sala'), 'crescent': ('Crescent and star', 'Mwezi mwandamo na nyota'), 'om': ('Om symbol', 'Alama ya Om'), 'dharma': ('Dharma wheel', 'Gurudumu la dharma'),
 'temple': ('Temple', 'Hekalu'), 'apple': ('Apple', 'Tufaha'), 'sheep': ('Sheep', 'Kondoo'), 'boat': ('Boat on the waves', 'Mashua kwenye mawimbi'), 'stick': ('Walking stick', 'Fimbo ya kutembelea'), 'church': ('Church', 'Kanisa'),
 'stars': ('Stars', 'Nyota'), 'fort': ('Fort', 'Ngome'), 'skull': ('Skull', 'Fuvu la kichwa'), 'parliament': ('Parliament building', 'Jengo la bunge'), 'sling': ('Sling and stone', 'Kombeo'), 'tent': ('Tent', 'Hema'),
 'egg': ('Egg', 'Yai'), 'mirror': ('Mirror', 'Kioo'), 'target': ('Goal', 'Lengo'), 'map': ('Map', 'Ramani'), 'pot': ('Cooking pot', 'Sufuria'), 'bean': ('Bean', 'Maharagwe'), 'gift': ('Gift', 'Zawadi'), 'bank': ('Bank', 'Benki'),
 'graph': ('Bar graph', 'Grafu ya miraba'), 'recycle3': ('Recycle', 'Tumia tena'), 'hammerwrench': ('Hammer and spanner', 'Nyundo na spana')}
NEW.update({'knife': ('Knife', 'Kisu'), 'drop': ('Water drop', 'Tone la maji'), 'rainbow': ('Rainbow', 'Upinde wa mvua'), 'car': ('Car', 'Gari'), 'road': ('Road', 'Barabara'), 'hospital': ('Hospital', 'Hospitali'),
 'pills': ('Medicine', 'Dawa'), 'germ': ('Germ', 'Vijidudu'), 'bowl': ('Bowl of food', 'Bakuli la chakula'), 'lightning': ('Lightning', 'Radi'), 'wind': ('Wind', 'Upepo'), 'ship': ('Ship', 'Meli'), 'plane': ('Aeroplane', 'Ndege'),
 'bridge': ('Bridge', 'Daraja'), 'factory': ('Factory', 'Kiwanda'), 'barn': ('Barn', 'Banda la shamba'), 'cow': ('Cow', "Ng'ombe"), 'camel': ('Camel', 'Ngamia'), 'acacia': ('Acacia tree', 'Mti wa mgunga'), 'desert': ('Desert', 'Jangwa'),
 'volcano': ('Volcano', 'Volkano'), 'wallet': ('Wallet', 'Pochi'), 'receipt': ('Receipt', 'Risiti'), 'soap': ('Soap', 'Sabuni'), 'brain': ('Brain', 'Ubongo'), 'bone': ('Bone', 'Mfupa'), 'lungs': ('Lungs', 'Mapafu'),
 'tooth': ('Tooth', 'Jino'), 'bed': ('Sleep', 'Usingizi'), 'footprints': ('Footprints', 'Nyayo'), 'moneybag': ('Bag of money', 'Mfuko wa pesa'), 'flower': ('Flower', 'Ua'), 'bird': ('Bird', 'Ndege'),
 'fruitbasket': ('Basket of fruit', 'Kikapu cha matunda'), 'anvil': ('Anvil', 'Fua'), 'clouds': ('Clouds', 'Mawingu'), 'handwash': ('Washing hands', 'Kunawa mikono'), 'cashbag': ('Cash', 'Pesa taslimu'),
 'arrowcycle': ('A cycle', 'Mzunguko'), 'scalebalance': ('Balance', 'Mizani'), 'road2': ('Winding road', 'Barabara inayopinda'), 'walkingpath': ('A path', 'Njia')})
NEW.update({'netball': ('Netball', 'Netiboli'), 'volleyball': ('Volleyball', 'Mpira wa wavu'), 'whistle': ('Whistle', 'Filimbi'), 'stopwatch': ('Stopwatch', 'Saa ya kupimia muda'), 'goggles': ('Swimming goggles', 'Miwani ya kuogelea'),
 'paintbrush': ('Paintbrush', 'Brashi ya kupaka rangi'), 'dancers': ('Dancers', 'Wacheza ngoma'), 'collage': ('Collage', 'Kolaji'), 'facepaint': ('Body make-up', 'Rangi ya mwili'), 'heartbeat': ('Heart rate', 'Mapigo ya moyo'),
 'staff': ('Music staff', 'Mistari ya muziki'), 'curtains': ('Stage', 'Jukwaa')})
# Kiswahili names for older pictures that Kiswahili modules use
SWX = {'dhow': 'Jahazi', 'pyramid': 'Piramidi', 'globe': 'Dunia', 'compassrose': 'Dira', 'thermometer': 'Kipimajoto', 'passport': 'Pasipoti', 'gavel': 'Nyundo ya hakimu', 'justice': 'Mizani ya haki', 'kiondo': 'Kiondo', 'kikoi': 'Kikoi', 'beads': 'Shanga', 'maize': 'Mahindi', 'seedling': 'Mche', 'shovel': 'Koleo', 'watertank': 'Tangi la maji', 'tank2': 'Tangi la maji', 'tapemeasure': 'Utepe wa kupimia', 'sewing': 'Cherehani', 'kale': 'Sukuma wiki', 'hen': 'Kuku', 'fish': 'Samaki', 'tilapia': 'Tilapia', 'neem': 'Mwarobaini', 'fruit': 'Matunda', 'calculator': 'Kikokotoo', 'smartphone': 'Simu janja', 'trophy': 'Kombe', 'medal': 'Nishani', 'football': 'Mpira wa miguu', 'athlete': 'Mwanariadha', 'piano': 'Piano', 'palette': 'Palete ya rangi', 'bible': 'Biblia', 'cross': 'Msalaba', 'crucifix': 'Msalaba wa Yesu', 'dove2': 'Njiwa', 'bread2': 'Mkate', 'loaves': 'Mikate', 'bandage': 'Bandeji', 'crown': 'Taji', 'quran': 'Kurani', 'tasbih': 'Tasbihi', 'mosque': 'Msikiti', 'minaret': 'Mnara wa msikiti', 'lotus': 'Ua la lotasi', 'buddha': 'Buddha', 'diya': 'Taa ya diya', 'turban': 'Kilemba', 'rings': 'Pete za ndoa', 'wreath': 'Shada la maua', 'babyshoes': 'Viatu vya mtoto', 'candle': 'Mshumaa', 'workers': 'Wafanyakazi', 'careers': 'Kazi', 'claypot': 'Chungu cha udongo', 'pottery': 'Ufinyanzi', 'hammer': 'Nyundo', 'copperwire': 'Waya ya shaba', 'alufoil': 'Karatasi ya alumini', 'rustnail': 'Msumari wenye kutu', 'leaf': 'Jani', 'turbine': 'Mtambo wa upepo', 'bicycle': 'Baiskeli', 'springbalance': 'Mizani ya chemchemi', 'scale': 'Mizani', 'gourd': 'Kibuyu', 'ballotbox': 'Sanduku la kura', 'lightbulb': 'Balbu', 'dictionary': 'Kamusi', 'dictionary2': 'Kamusi', 'handaxe': 'Shoka la mkono', 'stoneage': 'Enzi ya mawe', 'microphone': 'Maikrofoni', 'dustbin': 'Pipa la taka', 'openbook': 'Kitabu kilichofunguliwa', 'envelope': 'Bahasha', 'books': 'Vitabu', 'landscape': 'Mandhari', 'mask': 'Barakoa ya maigizo', 'actors': 'Waigizaji', 'lion': 'Simba',
       'zebra': 'Pundamilia', 'baobab': 'Mbuyu', 'trafficlight': 'Taa za barabarani', 'laptop': 'Kompyuta mpakato', 'goat': 'Mbuzi', 'handshake': 'Kupeana mkono', 'megaphone': 'Kipaza sauti', 'banknote': 'Noti ya pesa',
       'coin': 'Sarafu', 'stethoscope': 'Stetoskopu', 'fireext': 'Kizima moto', 'clock': 'Saa', 'radio': 'Redio', 'pen': 'Kalamu', 'plate': 'Mlo kamili', 'kenyaflag': 'Bendera ya Kenya', 'headphones': 'Vipokea sauti'}
PLAN = '''
en 1-1 | bubble handshake | newspaper tv books | toothbrush football | openbook calendar | pencil notebook
en 2-1 | note singer | scroll pen | flock sheep | landscape house | punct pencil
en 3-1 | lightbulb newspaper | magnifier books | clock calendar | tree scroll | notebook pen
en 4-1 | ear radio | magnifier dictionary | clock runner | mask people | notebook lightbulb
en 5-1 | mouth abc | dictionary2 laptop | palette hibiscus | bubble megaphone | envelope pen
en 6-1 | bubble handshake | scroll mouth | runner clock | lightbulb openbook | abc dictionary
en 7-1 | ear lion | eye landscape | people hands | family hands | notebook zebra
en 8-1 | stars baobab | scroll mountain | box ladder | note scroll | checklist pencil
en 9-1 | mouth abc | books medal | chain bubble | lion star | trophy notebook
en 10-1 | podium microphone | notebook pen | books fruit | openbook palette | suitcase checklist
en 11-1 | microphone people | newspaper briefcase | runner clock | lightbulb openbook | updown dictionary
en 12-1 | ear bubble | magnifier openbook | calendar clock | mask people | bubble pen
en 13-1 | ear scroll | magnifier lightbulb | chain pencil | tree mask | notebook shield
en 14-1 | abc mouth | notebook checklist | runner football | openbook trophy | eye athlete
en 15-1 | podium mappin | openbook clock | qmark bubble | scroll mappin | poster megaphone
cas 1-1 | people hands | collage camera | trophy heart
cas 1-2 | palette gallery | stageplay actors | heartbeat athlete | staff note | dancers drum
cas 2-1 | clock staff | staff note | note drum | clapping heart
cas 2-2 | collage camera | collage marathon2 | marathon2 sprintstart | trophy medal
cas 2-3 | note staff | staff piano | singer note | heart note
cas 2-4 | netball | netball whistle | netball dribble | netball runner | people trophy
cas 2-5 | recorder staff | paintbrush recorder | staff sheetmusic | recorder piano | heart recorder
cas 2-6 | volleyball | paintbrush volleyball | volleyball whistle | volleyball runner | handshake volleyball
cas 2-7 | scroll stageplay | scroll actors | actors costume | collage paintbrush | curtains megaphone
cas 2-8 | swimdive2 goggles | swimdive2 drop | butterfly swimdive2 | swimdive2 stopwatch | medal swimdive2
cas 2-9 | dancers map | dancers people | facepaint paintbrush | dancers drum | people heart
cas 3-1 | checklist eye | netball eye | dancers eye | stageplay eye | gallery eye | heart star
sw 1-1 | microphone people | openbook dustbin | bubble punct | people hands
sw 2-1 | mouth abc | books magnifier | envelope pen | syringe people
sw 3-1 | lion stars | mask actors | notebook goat | hands house
sw 4-1 | baobab river | openbook mouth | notebook tree | clock calendar
sw 5-1 | ear checklist | magnifier family | checklist notebook | calendar clock
sw 6-1 | ear trafficlight | openbook house | pen notebook | fireext shield
sw 7-1 | ear hands | notebook scroll | eye people | house family
sw 8-1 | podium laptop | landscape scroll | punct pencil | abc books
sw 9-1 | mouth abc | megaphone shop | notebook shop | abc banknote
sw 10-1 | lion zebra | mask people | envelope hands | updown abc
sw 11-1 | checklist bubble | books family | notebook school | runner abc
sw 12-1 | ear stethoscope | openbook plate | podium megaphone | pencil bubble
sw 13-1 | mask people | magnifier scroll | notebook handshake | qmark abc
sw 14-1 | bubble coin | magnifier piggybank | checklist notebook | abc house
sw 15-1 | ear newspaper | notebook scroll | laptop envelope | bubble punct
cre 1-1 | apple tree | raincloud apple | people hands
cre 1-2 | cross heart | crucifix bible | dove2 hands
cre 2-1 | tent stars | stars tent | stars family
cre 2-2 | scroll handshake | mask coin | hands stars
cre 2-3 | crown people | crown sling | bible hands
cre 3-1 | stick eye | eye hands | heart hands
cre 3-2 | boat raincloud | boat bible | raincloud people
cre 3-3 | house people | bandage heart | hands stethoscope
cre 4-1 | hands bible | bible church | church heart
cre 4-2 | sheep heart | people hands | sheep hands
cre 5-1 | flame dove2 | dove2 heart | church people
cre 5-2 | loaves hands | church bread2 | bandage heart
cre 6-1 | family house | people bubble | family handshake
cre 6-2 | shield lock | shield qmark | heart shield
cre 6-3 | heart hands | stethoscope shield | heart tree
cre 6-4 | people shield | heart bubble | handshake shield
cre 6-5 | piano athlete | palette trophy | shop piggybank
cre 6-6 | football piano | clock tv | books football
ire 1-1 | quran scroll | quran openbook | quran ear
ire 1-2 | quran books | quran calendar | quran checklist
ire 1-3 | quran family | quran hands | quran heart
ire 2-1 | books scroll | ear bubble | notebook books
ire 2-2 | scroll heart | scroll hands | scroll lightbulb
ire 3-1 | quran bible | books scroll | handshake people
ire 3-2 | stars shield | boat stick | hands books
ire 4-1 | raincloud prayermat | prayermat lightbulb | mosque crescent
ire 4-2 | kaaba people | kaaba checklist | kaaba tent
ire 5-1 | bubble hands | lightbulb people | handshake people
ire 5-2 | heart handshake | hands calendar | handshake shield
ire 5-3 | shield lock | shield qmark | shield hands
ire 6-1 | family bubble | people handshake | handshake heart
ire 6-2 | family scroll | checklist scroll | family house
ire 6-3 | shop scale | shop banknote | shop handshake
ire 6-4 | justice people | hands shield | handshake family
ire 7-1 | crown mosque | crown books | shield people
hre 1-1 | lotus buddha | buddha dharma | hands lotus
hre 2-1 | scroll books | scroll openbook | scroll books
hre 3-1 | dharma heart | om hands | heart hands
hre 3-2 | dharma buddha | dharma checklist | dharma hands
hre 4-1 | diya temple | temple people | temple handshake
hre 4-2 | temple diya | diya om | temple people
hre 5-1 | hands om | people heart | heart books
hre 6-1 | babyshoes diya | rings wreath | diya hands
hre 6-2 | babyshoes buddha | rings wreath | candle lotus
ss 1-1 | mirror target | target ladder | star trophy
ss 1-2 | mirror heart | raincloud mirror | heart star
ss 2-1 | people checklist | hands calendar | people poster
ss 3-1 | skull stoneage | stoneage handaxe | globe map
ss 3-2 | pyramid dhow | dhow mosque | pottery hammer
ss 3-3 | map tent | tent beads | hands people
ss 3-4 | people graph | family passport | graph map
ss 3-5 | people kiondo | handshake kikoi | shield people
ss 3-6 | bubble handshake | checklist people | handshake heart
ss 4-1 | map compassrose | ruler map | mountain river
ss 4-2 | sun raincloud | thermometer raincloud | sun maize
ss 4-3 | tree baobab | map tree | seedling recycle
ss 4-4 | fort map | pyramid map | fort pyramid
ss 5-1 | books kenyaflag | parliament gavel | scroll justice
ss 5-2 | hands justice | megaphone people | family shield
ss 5-3 | kenyaflag passport | people hands | handshake recycle
pt 1-1 | flame fireext | fireext shield | lock laptop
pt 1-2 | cpu keyboard mouse monitor | laptop printer | cpu shield
pt 1-3 | shield shop | gavel parliament | shield lock
pt 2-1 | smartphone envelope | bubble radio | laptop shield
pt 2-2 | ruler map | ruler calculator | ruler pencil
pt 2-3 | blocks laptop | blocks monitor | blocks checklist
pt 3-1 | plywood | plywood hammer | plywood house
pt 3-2 | claypot tiles | tiles pottery | tiles house
pt 4-1 | saw knife chisel | saw shield | saw chisel
pt 4-2 | shop map | mappin workers | map mappin
pt 5-1 | ledger calculator | ledger banknote | ledger notebook | ledger coin
pt 5-2 | banknote calendar | piggybank checklist | checklist calculator | shield banknote
pt 5-3 | shop megaphone | magnifier graph | shop mappin | handshake shield
pt 5-4 | piggybank bank | bank coin | piggybank calendar | shield bank
agri 1-1 | terrace soil | shovel terrace | seedling hands
agri 1-2 | raincloud watertank | calculator watertank | shovel watertank
agri 2-1 | kale seedling | shovel seedling | tapemeasure kale
agri 2-2 | poultry hen | poultry shovel | egg calculator
agri 2-3 | insect kale | spray neem | spray shield
agri 2-4 | fish tilapia | fish knife | hen knife
agri 2-5 | milk meat | milk pot | meat solardryer
agri 2-6 | plate fruit | plate calculator | plate kitchen
agri 3-1 | kitchen dustbin | kitchen broom | dustbin recycle
agri 4-1 | sewing tapemeasure | tapemeasure calculator | sewing house
agri 4-2 | trough watertank | trough pencil | trough hammer
agri 4-3 | smartphone laptop | sun smartphone | shield laptop
sci 1-1 | atom periodic | periodic abc | copperwire alufoil
sci 1-2 | states thermometer | thermometer graph | rustnail flame
sci 1-3 | flame fireext | fireext shield | flame shield
sci 2-1 | cell leaf | cell magnifier | magnifier cell
sci 2-2 | cell leaf | cell seedling | seedling stethoscope
sci 2-3 | calendar egg | shield hands | egg family | shield calendar
sci 3-1 | lightbulb sun | battery turbine | shield battery
sci 3-2 | knife springbalance | dam watertank | syringe bicycle
'''
place, used = {}, set()
for ln in PLAN.strip().splitlines():
    parts = [x.strip() for x in ln.split('|')]; sub, mid = parts[0].split()
    place.setdefault(sub, {})[mid] = {'t%d' % (i + 1): p.split() for i, p in enumerate(parts[1:])}
    for p in parts[1:]: used.update(p.split())
from pic_kw_g8 import KW
used |= set(KW)
pics = {}
missing = []
for k in sorted(used):
    if not os.path.exists(os.path.join(R, 'art', 'web', 'cut', 'x_%s.png' % k)): missing.append(k); continue
    if k in NEW: pics[k] = {'label': NEW[k][0], 'label_sw': NEW[k][1]}
    else:
        e = {'label': BASE[k]['label'] if k in BASE else k.capitalize()}
        if k in SWX: e['label_sw'] = SWX[k]
        pics[k] = e
json.dump({'pics': pics, 'place': place, 'kw': {k: v for k, v in KW.items() if k in pics}}, open(os.path.join(R, 'art', 'pic-plan-g8.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print(len(pics), 'pictures;', sum(len(t) for m in place.values() for t in m.values()), 'topics planned; missing images:', missing)
nolabel = sorted(k for k in used if k not in NEW and k not in SWX and k in [x for s in ('sw',) for m in place[s].values() for t in m.values() for x in t])
print('Kiswahili pictures without a Kiswahili label:', nolabel)
