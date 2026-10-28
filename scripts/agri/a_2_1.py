"""Grade 9 Agriculture and Nutrition 2.1 Organic Gardening (KICD design: 14 lessons)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from scimod import *

ID, TITLE = '2-1', 'Organic Gardening'
KIQ = ['Why should we practise organic gardening?', 'How can we produce food crops through organic gardening?']
OUT = [('a', 'Explain organic gardening practices in crop production'), ('b', 'Grow a crop using organic gardening practices'), ('c', 'Appreciate the importance of organic gardening in production of healthy foods')]
GLOSS = [('Organic gardening', 'Growing crops without artificial fertilisers or chemical pesticides, using natural materials instead.'), ('Compost', 'Rotted plant and animal waste used to feed the soil.'), ('Organic manure', 'Manure from animal droppings and rotted plant material.'), ('Organic pesticide', 'A natural spray made from plants, such as neem, chilli or garlic, to control pests.'), ('Mulch', 'A layer of dry grass or leaves spread on the soil to keep it moist and control weeds.'),
         ('Foliar feed', 'A liquid fertiliser sprayed on leaves.'), ('Mexican sunflower', 'A common plant (Tithonia) whose leaves are used to make manure and liquid feed.'), ('Crop rotation', 'Growing different crops on the same piece of land in turn.'), ('Agro-chemicals', 'Artificial fertilisers and pesticides.')]

def bed(x=140, y=190, rows=4, cols=8):
    o = [BX(x, y, 500, 240, '#8c6a3f')]
    for r in range(rows):
        for c in range(cols): o += [DT(x + 40 + c * 60, y + 40 + r * 55, GR, 10), LN((x + 40 + c * 60, y + 40 + r * 55), (x + 40 + c * 60, y + 22 + r * 55), GR, width=3)]
    return o

def notes():
    a = board('Organic gardening practices', [
        B('Organic gardening is growing crops without artificial fertilisers and chemical pesticides. Gardeners feed the soil with natural materials and control pests in natural ways. The food is free from agro-chemicals and is healthy and safe.', head('What is organic gardening?'), steps(['no artificial fertilisers', 'no chemical pesticides', 'natural materials instead', 'healthy, safe food'], 160, 225, dy=80, s=48, colors=[RD, RD, GR, Y]), clear=True),
        B('Organic manure feeds the soil. Compost is made from rotted vegetable waste, and farmyard manure comes from animal droppings. Mexican sunflower leaves can be mixed into the soil as green manure. Manure adds nutrients and improves soil structure.', head('Organic manure'), steps(['compost: rotted plant waste', 'farmyard manure', 'Mexican sunflower leaves', 'adds nutrients, improves soil'], 160, 225, dy=80, s=46, colors=[GR, OR, Y, BL]), clear=True),
        B('Organic pesticides control pests. Spray a mixture of neem leaves, or of chilli and garlic, or of wood ash and soap, on the plants. Pick off large pests by hand, and plant crops that repel pests, such as marigold, near vegetables.', head('Organic pesticides'), steps(['neem leaf spray', 'chilli and garlic spray', 'wood ash', 'hand picking, marigold'], 160, 225, dy=80, s=48, colors=[GR, RD, GY, Y]), clear=True),
        B('Control weeds without chemicals. Weed by hand or with a hoe, and spread mulch of dry grass over the soil. Mulch stops weeds growing, keeps the soil moist, and rots to feed the soil. Rotate crops and intercrop to keep soil and plants healthy.', head('Weeds and mulch'), steps(['hand weeding and hoeing', 'mulch: stops weeds, keeps water', 'rotate the crops', 'intercrop'], 160, 225, dy=80, s=46, colors=[OR, GR, BL, Y]), clear=True),
        B('Organic foliar feed gives plants a quick boost. Soak chopped Mexican sunflower leaves, or animal waste in a sack, in a drum of water for two or three weeks. Dilute the liquid with clean water and spray or pour it on the plants.', head('Liquid feed'), steps(['soak leaves or manure in water', 'leave for 2 to 3 weeks', 'dilute with clean water', 'spray or pour on plants'], 160, 225, dy=80, s=46, colors=[GR, BL, OR, Y]), clear=True),
    ])
    b = board('Growing a crop organically', [
        B('Choose a short-season crop that grows quickly, such as a vegetable like kale or spinach, a legume like cowpeas, or a spice crop like coriander. Choose a sunny place near water, and make a plan for the crop.', head('Choose and plan'), steps(['short-season crop: kale, spinach', 'legume: cowpeas, beans', 'spice: coriander', 'sunny site near water'], 160, 225, dy=80, s=46, colors=[GR, OR, Y, BL]), clear=True),
        B('Prepare the bed. Dig the soil deeply, break the lumps, and mix in plenty of compost or well-rotted manure. Make the bed level, and mark rows. Plant seeds or seedlings at the correct spacing, and water them well.', head('Prepare and plant'), *bed(), steps(['dig and mix in compost', 'mark rows, plant at spacing', 'water well', 'mulch the bed'], 760, 230, dy=70, s=34, colors=[OR, GR, BL, Y]), clear=True),
        B('Care for the crop. Water regularly, weed, mulch, and check for pests. Use organic pesticides if needed, and organic foliar feed every two weeks. Keep a record of what you do, the dates and the results.', head('Care for the crop'), steps(['water, weed and mulch', 'check for pests: organic spray', 'foliar feed every two weeks', 'keep a record'], 160, 225, dy=80, s=46, colors=[BL, GR, OR, Y]), clear=True),
        B('Harvest at the right time, handling the crop gently. Wash it with clean water. Be honest: say that you used only organic practices. Share your experiences with your class, and share what you grew.', head('Harvest and share'), steps(['harvest at the right stage', 'wash with clean water', 'be honest about the methods', 'share your experiences'], 160, 225, dy=80, s=46, colors=[GR, BL, OR, Y]), clear=True),
    ])
    c = board('Why organic gardening?', [
        B('Organic gardening gives healthy food with no chemical residues. It improves the soil, protects pollinators and water from chemicals, and costs less because we use our own compost and plant sprays. It is safe for the gardener and good for health.', head('Healthy food'), steps(['no chemical residues in food', 'improves the soil', 'protects bees and water', 'low cost, safe for the gardener'], 160, 225, dy=80, s=46, colors=[GR, BL, Y, OR]), clear=True),
        B('Work as a team, and be honest when you declare your organic practices. Using organic ways also helps food security and nutrition, because everyone can grow vegetables at home. Appreciate how organic gardening produces healthy foods.', head('Teamwork and honesty'), steps(['team work', 'honesty about practices', 'vegetables at home: nutrition', 'healthy foods for all'], 160, 225, dy=80, s=46, colors=[BL, Y, GR, OR]), clear=True),
    ])
    return {'t1': [a], 't2': [b], 't3': [c]}

def practice():
    return {'t1': [SORT('Is it an organic or a non-organic practice?', [('o', 'Organic'), ('n', 'Not organic')], [('Using compost', 'o'), ('Neem leaf spray', 'o'), ('Mulching with dry grass', 'o'), ('Artificial fertiliser', 'n'), ('Chemical pesticide spray', 'n'), ('Hand weeding', 'o')]),
                   MATCH('Match each practice to its use', [('Compost', 'Feeds the soil'), ('Neem spray', 'Controls pests'), ('Mulch', 'Stops weeds and keeps soil moist'), ('Foliar feed', 'A liquid feed sprayed on leaves')])],
            't2': [ORDER('Put the steps of growing a vegetable organically in order', ['Choose a short-season crop and a sunny site', 'Dig and mix in compost', 'Plant seeds or seedlings', 'Water and mulch', 'Control pests and weeds organically', 'Harvest and wash']),
                   ACT('Organic vegetable bed', 'Grow a crop with organic practices.', ['Choose a short-season vegetable, legume or spice crop.', 'Prepare a bed with compost and plant it.', 'Mulch, weed by hand and spray a neem or chilli-garlic mixture if pests appear.', 'Keep a record of what you do and how the crop grows.'], 'Wash your hands after handling soil and manure, and wear gloves for sprays.')],
            't3': [SCEN('Healthy vegetables', 'A neighbour sprays strong chemicals on vegetables and says they are the best. What can you say about organic vegetables?', ('They have no chemical residues, so they are safer and healthier', 'Correct! Organic food is grown without agro-chemicals.'), [('They are dangerous', 'Organic vegetables are safe and healthy.'), ('There is no difference', 'Chemical residues are avoided in organic gardening.')]),
                   ACT('Class presentation', 'Present the importance of organic gardening.', ['List three benefits of organic gardening.', 'Explain how it protects health and the environment.', 'Say how families can start an organic garden at home.'])]}

def revision():
    RV, EX = {}, {}
    RV['t1'] = [Q('What are the organic gardening practices in crop production?', TB(['Practice', 'What is done'], ['Organic manure', 'Compost, farmyard manure, Mexican sunflower leaves'], ['Organic pesticides', 'Neem, chilli and garlic, wood ash; hand picking'], ['Weed control', 'Hand weeding, hoeing and mulching'], ['Organic foliar feed', 'Soak leaves or manure in water, dilute, spray'], ['Crop rotation and intercropping', 'Keep soil and plants healthy']))]
    EX['t1'] = [('Name four organic gardening practices. (4 marks)', 'Compost, organic pesticides, mulching, hand weeding.')]
    RV['t2'] = [Q('How can we produce food crops through organic gardening?', OL('Choose a <b>short-season crop</b> (vegetable, legume or spice) and a sunny site.', 'Prepare the bed with <b>compost</b>.', 'Plant, <b>water</b> and <b>mulch</b>.', 'Control weeds and pests <b>organically</b>; feed with organic foliar feed.', 'Harvest, wash and keep a record.'), kiq=True)]
    EX['t2'] = [('Describe how to grow kale organically. (4 marks)', 'Prepare the bed with compost, plant, mulch, water, use organic sprays, harvest.')]
    RV['t3'] = [Q('Why should we practise organic gardening?', UL('It gives <b>healthy food</b> with no chemical residues.', 'It <b>improves the soil</b> and protects bees and water.', 'It <b>costs less</b> and is safe for the gardener.'), kiq=True)]
    EX['t3'] = [('Give two reasons for practising organic gardening. (2 marks)', 'Healthy food with no chemicals; improves the soil.')]
    return RV, EX

def quiz():
    T = [o[1] for o in OUT]; Q_ = {}
    Q_['t1'] = [mcq(T[0], 'Organic gardening avoids:', 'Artificial fertilisers and chemical pesticides', ['Water', 'Sunlight', 'Seeds']), mcq(T[0], 'Compost is made from:', 'Rotted plant waste', ['Plastic', 'Metal', 'Stones']), mcq(T[0], 'Mulch is used to:', 'Keep soil moist and stop weeds', ['Kill the crop', 'Make noise', 'Make soil acidic']), mcq(T[0], 'An organic pesticide is:', 'Neem leaf spray', ['A chemical spray', 'Diesel', 'Bleach']), tf(T[0], 'Mexican sunflower leaves can be used as manure.', True)]
    Q_['t2'] = [mcq(T[1], 'A short-season crop is one that:', 'Grows and matures quickly', ['Takes many years', 'Needs no water', 'Never grows']), mcq(T[1], 'Which is a vegetable crop?', 'Kale', ['Wheat grain', 'Maize cob', 'Fire wood']), mcq(T[1], 'We keep a record to:', 'Track what we do and the results', ['Waste paper', 'Hide mistakes', 'Stop weeding']), tf(T[1], 'We should be honest about the organic methods we use.', True)]
    Q_['t3'] = [mcq(T[2], 'Organic food is:', 'Free from chemical residues', ['Full of chemicals', 'Unsafe', 'Always expensive']), tf(T[2], 'Organic gardening protects bees and water.', True)]
    return Q_

def module():
    NT, PR, (RV, EX), QZ = notes(), practice(), revision(), quiz()
    import agrix
    O2, NT, PR, RV, EX, QZ = combine(OUT, NT, PR, RV, EX, QZ, agrix.exts(ID, len(OUT)))
    return assemble(ID, TITLE, KIQ, O2, GLOSS, NT, PR, RV, EX, QZ, [('Growing crops without chemicals', 'organic gardening'), ('Rotted plant waste', 'compost'), ('A layer of dry grass on the soil', 'mulch'), ('Alternating crops on the same land', 'crop rotation')], hero='zuri')
