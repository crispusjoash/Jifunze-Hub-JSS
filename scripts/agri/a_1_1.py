"""Grade 9 Agriculture and Nutrition 1.1 Conserving Animal Feed: Hay (KICD design: 12 lessons)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from scimod import *

ID, TITLE = '1-1', 'Conserving Animal Feed: Hay'
KIQ = ['How can hay conservation contribute to coping with drought?']
OUT = [('a', 'Describe methods of conserving forage in coping with drought'), ('b', 'Conserve forage to cope with drought'), ('c', 'Adopt conservation of forage in coping with drought')]
GLOSS = [('Forage', 'Grass and other plants that animals eat.'), ('Hay', 'Grass or legumes that are cut and dried so they can be stored as animal feed.'), ('Drought', 'A long period with little or no rain, when pasture dries up.'), ('Standing forage', 'Pasture left uncut in the field to dry and be grazed later.'), ('Bale', 'Hay pressed tightly into a block and tied.'),
         ('Crop residues', 'What remains of crops after harvest, such as maize stover and straw.'), ('Curing', 'Drying cut grass in the sun until it is dry enough to store.'), ('Disaster risk reduction', 'Preparing in advance so that a disaster such as drought does less harm.')]

def bale(x, y, w=170, h=90):
    o = [BX(x, y, w, h, '#c9a86b')]
    for i in range(1, 4): o.append(LN((x + 6, y + i * h / 4), (x + w - 6, y + i * h / 4), '#e8c98a', width=3))
    return o + [LN((x + w * 0.33, y), (x + w * 0.33, y + h), GY, width=3), LN((x + w * 0.66, y), (x + w * 0.66, y + h), GY, width=3)]

def notes():
    a = board('Conserving forage', [
        B('In the rainy season grass is plentiful, but in a drought pasture dries up and animals go hungry. Farmers can conserve forage in the good season and use it in the dry season. This is a way of reducing the risk of drought.', head('Why conserve forage?'), steps(['rainy season: plenty of grass', 'drought: pasture dries up', 'conserve now, feed later', 'animals stay alive and healthy'], 160, 225, dy=80, s=46, colors=[GR, OR, BL, Y]), clear=True),
        B('Hay making. Cut grass or legumes when they are flowering, as they have most food value. Spread them to dry in the sun for a few days, turning them to dry evenly. Hay is ready when it is dry, but still green and sweet-smelling.', head('Making hay'), steps(['cut at flowering', 'spread to dry in the sun', 'turn to dry evenly', 'ready: dry, green, sweet-smelling'], 160, 225, dy=80, s=46, colors=[GR, Y, BL, OR]), clear=True),
        B('Other ways of conserving forage: stack the dry hay in a stack under cover, press it into bales, or leave pasture to stand and dry in the field. Crop residues such as maize stover and straw can also be dried and stored.', head('Other methods'), steps(['stacking the dry hay', 'baling: pressed blocks', 'standing forage', 'maize stover and straw'], 160, 225, dy=80, s=46, colors=[BL, GR, OR, Y]), clear=True),
    ])
    b = board('Conserving hay', [
        B('Box baling is a simple way to make bales at home. Use a strong wooden box with no lid and no bottom. Put twine in the box, fill it with dry hay in layers, press it down firmly with your feet, then tie and remove the bale.', head('Box baling'), *bale(600, 250), W('wooden box', 300, 220, s=40, c=Y, k='center'), steps(['lay twine in the box', 'fill with dry hay in layers', 'press down firmly', 'tie and lift out the bale'], 130, 260, dy=62, s=38, colors=[BL, GR, OR, Y]), clear=True),
        B('Bales can be made from maize stover and straw too. These residues are low in food value, so mix them with better hay or supplement with minerals. Use only dry material, because wet hay rots and grows mould.', head('Use local materials'), steps(['maize stover, straw, dry grass', 'use only dry material', 'wet hay rots and moulds', 'mix with better feed if possible'], 160, 225, dy=80, s=44, colors=[OR, GR, RD, BL]), clear=True),
        B('Store hay well. Keep bales dry, in a shed or stack covered with a roof or canvas, raised off the ground. Keep them away from fire, rain, rodents and termites. Check them from time to time for heat or mould.', head('Store it safely'), steps(['dry place, roof over it', 'raised off the ground', 'away from fire, rain, rodents', 'check for heat and mould'], 160, 225, dy=80, s=46, colors=[BL, GR, RD, OR]), clear=True),
    ])
    c = board('Adopting hay conservation', [
        B('Households can adopt forage conservation. Each family can cut and bale hay in the rainy season, share a bale press, and store enough for the dry months. Conserved feed saves animals during drought, so farmers do not have to sell them cheaply.', head('At home'), steps(['cut and bale in the rainy season', 'share equipment', 'store enough for the dry months', 'avoid selling animals at a loss'], 160, 225, dy=80, s=44, colors=[GR, BL, OR, Y]), clear=True),
        B('Hay conservation is disaster risk reduction. When the community shares conserved feed, there is peace and no fighting for scarce pasture. It also links to climate change: droughts are more common, so we must prepare.', head('Disaster risk reduction'), steps(['prepare before drought', 'share feed: peaceful living', 'adapts to climate change'], 160, 240, dy=95, s=48, colors=[BL, GR, OR]), clear=True),
    ])
    return {'t1': [a], 't2': [b], 't3': [c]}

def practice():
    return {'t1': [MATCH('Match each term to its meaning', [('Forage', 'Grass and plants animals eat'), ('Hay', 'Cut and dried grass stored as feed'), ('Standing forage', 'Pasture left to dry in the field'), ('Crop residues', 'Maize stover and straw'), ('Drought', 'A long period without rain')]),
                   ORDER('Put the steps of making hay in order', ['Cut the grass at flowering', 'Spread it to dry in the sun', 'Turn it to dry evenly', 'Check it is dry but still green', 'Store it'])],
            't2': [ORDER('Put the steps of box baling in order', ['Lay twine in the box', 'Fill the box with dry hay in layers', 'Press the hay down firmly', 'Tie the twine', 'Lift out and store the bale']),
                   SORT('Is it a good or a poor way to store hay?', [('g', 'Good'), ('p', 'Poor')], [('Dry shed with a roof', 'g'), ('Raised off the ground', 'g'), ('Left in the rain', 'p'), ('Near a fire', 'p'), ('Checked for mould', 'g')]),
                   ACT('Make a hay bale', 'Conserve forage by box baling.', ['Cut dry grass or collect maize stover and straw.', 'Place twine in a wooden box and fill it with dry hay in layers.', 'Press down, tie, and remove the bale.', 'Store it in a dry place.'], 'Use tools with care and watch for splinters. Keep hay away from fire.')],
            't3': [SCEN('Dry season plan', 'A family has plenty of grass after the rains. What should they do to protect their animals in the dry season?', ('Cut, dry and bale hay and store it in a dry place', 'Correct! Conserving forage prepares for drought.'), [('Let all the grass go to waste', 'The animals will go hungry later.'), ('Sell the animals at once', 'It is better to keep them fed with stored hay.')]),
                   ACT('Class presentation', 'Present how households can conserve forage.', ['List three ways a family can conserve forage.', 'Explain how conserved hay helps in drought.', 'Say how neighbours can share hay peacefully.'])]}

def revision():
    RV, EX = {}, {}
    RV['t1'] = [Q('What are the methods of conserving forage to cope with drought?', TB(['Method', 'What is done'], ['Hay making', 'Cut at flowering, dry in the sun, turn, store'], ['Stacking', 'Pile the dry hay under cover'], ['Baling', 'Press the dry hay into tied bales'], ['Standing forage', 'Leave pasture to dry in the field and graze later'], ['Crop residues', 'Dry and store maize stover and straw']), kiq=True)]
    EX['t1'] = [('Name three methods of conserving forage. (3 marks)', 'Hay making, baling, stacking (or standing forage).')]
    RV['t2'] = [Q('How do we conserve forage by box baling?', OL('Lay twine in a strong wooden box with no lid or bottom.', 'Fill it with <b>dry</b> hay in layers.', 'Press it down firmly.', 'Tie the twine and lift out the bale.', 'Store it <b>dry, raised, away from fire, rain and rodents</b>.'))]
    EX['t2'] = [('Describe how to make a hay bale using a box. (4 marks)', 'Lay twine, fill the box with dry hay in layers, press, tie and remove.')]
    RV['t3'] = [Q('Why should we adopt conservation of forage?', UL('It feeds animals during <b>drought</b> and avoids selling them cheaply.', 'It is <b>disaster risk reduction</b> and helps us adapt to climate change.', 'Sharing conserved feed promotes <b>peaceful coexistence</b>.'), kiq=True)]
    EX['t3'] = [('Explain how hay conservation helps in coping with drought. (3 marks)', 'It provides feed for animals in the dry season, so they survive and are not sold cheaply.')]
    return RV, EX

def quiz():
    T = [o[1] for o in OUT]; Q_ = {}
    Q_['t1'] = [mcq(T[0], 'Hay is best cut when the grass is:', 'Flowering', ['Dead', 'Wet', 'Seedless']), mcq(T[0], 'Hay is ready for storing when it is:', 'Dry', ['Dripping wet', 'Frozen', 'Rotten']), mcq(T[0], 'Which is a crop residue?', 'Maize stover', ['Fresh milk', 'Water', 'Soil']), tf(T[0], 'Forage can be conserved during the rainy season for use in drought.', True)]
    Q_['t2'] = [mcq(T[1], 'To store bales we should keep them:', 'Dry and off the ground', ['In the rain', 'Near a fire', 'In a river']), mcq(T[1], 'Wet hay:', 'Rots and grows mould', ['Stores well', 'Is better feed', 'Never spoils']), mcq(T[1], 'Box baling uses:', 'A wooden box and twine', ['A tractor only', 'A car', 'Water']), tf(T[1], 'We should check stored hay for heat and mould.', True)]
    Q_['t3'] = [mcq(T[2], 'Conserving hay helps a farmer to:', 'Feed animals in drought', ['Stop the rain', 'Avoid planting', 'Sell all animals']), mcq(T[2], 'Hay conservation is an example of:', 'Disaster risk reduction', ['Disaster', 'Pollution', 'Poaching']), tf(T[2], 'Sharing feed in drought can help communities live peacefully.', True)]
    return Q_

def module():
    NT, PR, (RV, EX), QZ = notes(), practice(), revision(), quiz()
    import agrix
    O2, NT, PR, RV, EX, QZ = combine(OUT, NT, PR, RV, EX, QZ, agrix.exts(ID, len(OUT)))
    return assemble(ID, TITLE, KIQ, O2, GLOSS, NT, PR, RV, EX, QZ, [('Grass animals eat', 'forage'), ('Dried grass stored as feed', 'hay'), ('Long period without rain', 'drought'), ('Hay pressed into a block', 'bale')], hero='baraka')
