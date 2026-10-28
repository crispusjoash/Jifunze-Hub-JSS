"""Grade 9 Agriculture and Nutrition 2.2 Storage of Crop Produce (KICD design: 10 lessons)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from scimod import *

ID, TITLE = '2-2', 'Storage of Crop Produce'
KIQ = ['How can we prepare a storage facility in readiness for storage of crop produce?', 'How should crop produce be managed during storage?']
OUT = [('a', 'Explain ways of preparing storage structures before storing crop produce'), ('b', 'Prepare an existing storage structure in readiness for storing crop produce'), ('c', 'Manage stored crop produce to reduce spoilage'), ('d', 'Show responsibility in managing stored crop produce to reduce spoilage')]
GLOSS = [('Storage structure', 'A place for keeping harvested produce, such as a granary, store room, container or bag.'), ('Granary', 'A traditional store for grain, often raised off the ground.'), ('Moisture content', 'The amount of water in grain or other produce.'), ('Post-harvest loss', 'Produce lost after harvest because of spoilage, pests or poor storage.'), ('Aflatoxin', 'A poison made by mould growing on stored grain and groundnuts that are damp.'),
         ('Weevils', 'Small beetles that eat stored grain.'), ('Ventilation', 'Movement of fresh air through a store.'), ('Rodents', 'Rats and mice, which eat and spoil stored produce.')]

def granary(x=300, y=200):
    return [PG([(x - 90, y + 40), (x + 90, y + 40), (x + 90, y + 170), (x - 90, y + 170)], WH, fill='#c9a86b'), PG([(x - 110, y + 40), (x, y - 20), (x + 110, y + 40)], WH, fill='#8c6a3f'), LN((x - 70, y + 170), (x - 70, y + 220), WH, width=6), LN((x + 70, y + 170), (x + 70, y + 220), WH, width=6), LN((x - 100, y + 215), (x + 100, y + 215), GY, width=3), W('granary', x, y + 270, s=34, c=Y, k='center')]

def notes():
    a = board('Preparing a store', [
        B('Good storage keeps produce safe from spoilage. A storage structure can be a container, a store room, a granary or storage bags. Before storing a new harvest, we must prepare the store so that pests and moisture do not spoil it.', head('Why prepare the store?'), *granary(300, 190), steps(['container, store room, granary, bags', 'prepare before storing', 'keep out pests and damp'], 640, 240, dy=80, s=36, colors=[BL, GR, OR]), clear=True),
        B('Preparation steps. Empty out all old produce. Clean the store by sweeping and scrubbing, and dust off cobwebs. Dry it in the sun if it is damp. Seal cracks and holes, and repair the leaking roof, so pests and rain cannot get in.', head('Preparation steps'), steps(['empty out old produce', 'sweep, scrub, dust', 'dry the store', 'seal cracks, repair leaks', 'guard against rodents'], 160, 205, dy=62, s=46, colors=[BL, GR, Y, OR, RD]), clear=True),
        B('Control rodents with rat guards on the legs of a raised store, traps, and tidy surroundings. Keep the area around the store clear of weeds and rubbish. Use only safe, recommended treatments, and keep chemicals away from food.', head('Rodents and chemicals'), steps(['rat guards, traps', 'clear the surroundings', 'use only safe, recommended treatments', 'keep chemicals away from food'], 160, 225, dy=80, s=44, colors=[RD, GR, OR, BL]), clear=True),
    ])
    b = board('Preparing an existing store', [
        B('Practise on a store at your school or home. Inspect it first for cracks, holes, leaks and signs of rodents and insects. List what must be done, and plan who will do each job, so that the work is shared fairly.', head('Inspect and plan'), steps(['inspect: cracks, leaks, droppings', 'list what must be done', 'share the work fairly'], 160, 240, dy=95, s=48, colors=[BL, OR, GR]), clear=True),
        B('Then do the work. Wear gloves and a mask for dusty jobs. Remove old produce and sweep, clean, and dry the store. Seal the cracks with mortar, repair the roof, fit rat guards, and keep the door tight. Check the finished store.', head('Do the work'), steps(['wear gloves and a mask', 'remove, sweep, clean, dry', 'seal cracks, fix the roof', 'rat guards and a tight door'], 160, 225, dy=80, s=46, colors=[RD, BL, GR, OR]), clear=True),
    ])
    c = board('Managing stored produce', [
        B('Store only dry, clean produce. Grain and pulses must be fully dry before storing, or they will go mouldy. Test by biting a grain to see if it is hard, or use a moisture meter. For maize the moisture should be about 13 percent.', head('Check the moisture'), steps(['store only clean, dry produce', 'bite test: grain is hard', 'moisture meter if available', 'maize: about 13% moisture'], 160, 225, dy=80, s=46, colors=[BL, GR, OR, Y]), clear=True),
        B('Look after the produce in store. Keep the store well ventilated so that air moves through it. Stack bags on pallets, away from the walls. Turn or dry the produce from time to time, and check it often for weevils, mould and rodents.', head('Look after it'), steps(['ventilate the store', 'stack bags on pallets', 'turn or dry from time to time', 'check for weevils, mould, rodents'], 160, 225, dy=80, s=46, colors=[BL, GR, OR, RD]), clear=True),
        B('Remove spoilt produce at once and dispose of it safely. Do not use mouldy grain for food or feed, because it may contain aflatoxin, a poison. Keep records of what you store, and use the oldest produce first.', head('Spoilt produce'), steps(['remove spoilt produce at once', 'mouldy grain: aflatoxin poison', 'keep records', 'use the oldest produce first'], 160, 225, dy=80, s=46, colors=[RD, RD, BL, GR]), clear=True),
    ])
    d = board('Taking responsibility', [
        B('Managing stored produce is a team job. Share tasks such as cleaning, checking and turning the produce, and be reliable. Good care prevents post-harvest losses, saves food and money, and keeps the family or school food-secure.', head('A shared duty'), steps(['share the chores', 'be reliable', 'prevents post-harvest loss', 'food security'], 160, 225, dy=80, s=48, colors=[BL, GR, OR, Y]), clear=True),
        B('Food safety matters. Aflatoxin in mouldy grain can make people and animals very ill. By storing dry grain, keeping the store clean and well ventilated, and removing spoilt produce, we protect everyone\'s health.', head('Food safety'), steps(['dry grain, clean store', 'good ventilation', 'remove spoilt produce', 'protect everyone\'s health'], 160, 225, dy=80, s=46, colors=[BL, GR, OR, RD]), clear=True),
    ])
    return {'t1': [a], 't2': [b], 't3': [c], 't4': [d]}

def practice():
    return {'t1': [ORDER('Put the steps of preparing a store in order', ['Empty out the old produce', 'Sweep, scrub and dust the store', 'Dry the store', 'Seal cracks and repair leaks', 'Fit rat guards and check']),
                   SORT('Does the action prepare a store well?', [('y', 'Good preparation'), ('n', 'Poor preparation')], [('Seal cracks in the wall', 'y'), ('Repair the leaking roof', 'y'), ('Store new grain on top of old', 'n'), ('Leave rubbish near the store', 'n'), ('Fit rat guards on the legs', 'y')])],
            't2': [ACT('Prepare a store', 'Prepare a storage structure at school or home.', ['Inspect the store for cracks, leaks and signs of rodents and insects.', 'Empty, sweep, clean and dry it.', 'Seal cracks, repair leaks and fit rat guards.', 'Check the finished job and report.'], 'Wear gloves and a mask for dust, and watch out for snakes and sharp objects.')],
            't3': [SORT('Does the action reduce spoilage of stored grain?', [('y', 'Reduces spoilage'), ('n', 'Increases spoilage')], [('Dry grain before storing', 'y'), ('Store damp grain', 'n'), ('Ventilate the store', 'y'), ('Check for weevils often', 'y'), ('Leave spoilt grain in the store', 'n')]),
                   SCEN('Mouldy maize', 'You find some mouldy maize in the store. What should you do?', ('Remove it at once and dispose of it safely; do not eat it or feed it to animals', 'Correct! Mouldy grain may contain aflatoxin.'), [('Mix it with good maize', 'That spoils the good maize.'), ('Feed it to the chickens', 'Aflatoxin can harm animals too.')])],
            't4': [SCEN('A shared store', 'A school store keeps getting rats. Who is responsible for keeping it clean?', ('Everyone who uses it, by sharing tasks and checking it regularly', 'Correct! Responsibility is shared.'), [('Nobody', 'The store will be spoilt.'), ('Only the rats', 'People must look after the store.')])]}

def revision():
    RV, EX = {}, {}
    RV['t1'] = [Q('How do we prepare a storage structure before storing crop produce?', OL('<b>Empty</b> the old produce.', 'Sweep, scrub and <b>dust</b> the store; dry it.', 'Seal <b>cracks</b> and repair <b>leaks</b>.', 'Control <b>rodents</b> with rat guards and traps.', 'Clear the surroundings.'), kiq=True)]
    EX['t1'] = [('List four ways of preparing a store. (4 marks)', 'Empty it, clean it, seal cracks, control rodents.')]
    RV['t2'] = [Q('How do we prepare an existing storage structure?', UL('<b>Inspect</b> for cracks, leaks and signs of pests.', '<b>Clean, dry, seal and repair</b> it, and fit rat guards.', 'Check the finished work and <b>share</b> the jobs fairly.'))]
    EX['t2'] = [('State two things to check when inspecting a store. (2 marks)', 'Cracks and leaks; signs of rodents.')]
    RV['t3'] = [Q('How should crop produce be managed during storage?', UL('Store only <b>clean, dry</b> produce (maize about 13% moisture).', '<b>Ventilate</b> the store; stack bags on pallets.', '<b>Check</b> for weevils, mould and rodents; turn or dry the produce.', '<b>Remove spoilt produce</b>; never eat mouldy grain (<b>aflatoxin</b>).', 'Use the oldest produce first.'), kiq=True)]
    EX['t3'] = [('Give three ways of managing stored grain. (3 marks)', 'Store it dry, ventilate the store, check for pests.')]
    RV['t4'] = [Q('Why should we show responsibility in managing stored produce?', UL('It prevents <b>post-harvest losses</b> and saves food and money.', 'It protects <b>food safety</b> and prevents aflatoxin poisoning.', 'It supports <b>food security</b> and teamwork.'))]
    EX['t4'] = [('Explain why proper storage is important. (2 marks)', 'It prevents losses and keeps food safe.')]
    return RV, EX

def quiz():
    T = [o[1] for o in OUT]; Q_ = {}
    Q_['t1'] = [mcq(T[0], 'Before storing new grain we should:', 'Empty and clean the store', ['Add water', 'Leave old grain', 'Open the roof']), mcq(T[0], 'Cracks in a store should be:', 'Sealed', ['Left open', 'Widened', 'Painted red']), mcq(T[0], 'Rat guards are fitted to:', 'Keep rodents out', ['Attract rats', 'Hold the roof', 'Dry the grain']), tf(T[0], 'A store with a leaking roof is not ready for grain.', True)]
    Q_['t2'] = [mcq(T[1], 'First step in preparing an existing store is to:', 'Inspect it', ['Fill it', 'Paint it', 'Lock it']), tf(T[1], 'Gloves and a mask should be worn for dusty jobs.', True)]
    Q_['t3'] = [mcq(T[2], 'Grain should be stored when it is:', 'Dry', ['Wet', 'Mouldy', 'Sprouting']), mcq(T[2], 'Mould on grain can produce:', 'Aflatoxin', ['Vitamins', 'Sugar', 'Oil']), mcq(T[2], 'Weevils are:', 'Beetles that eat stored grain', ['Birds', 'Plants', 'Rain']), tf(T[2], 'We should use the oldest produce first.', True)]
    Q_['t4'] = [mcq(T[3], 'Responsible storage prevents:', 'Post-harvest loss', ['Rain', 'Harvest', 'Planting']), tf(T[3], 'Sharing store chores is part of responsibility.', True)]
    return Q_

def module():
    NT, PR, (RV, EX), QZ = notes(), practice(), revision(), quiz()
    import agrix
    O2, NT, PR, RV, EX, QZ = combine(OUT, NT, PR, RV, EX, QZ, agrix.exts(ID, len(OUT)))
    return assemble(ID, TITLE, KIQ, O2, GLOSS, NT, PR, RV, EX, QZ, [('A place for keeping harvested produce', 'storage'), ('A traditional store for grain', 'granary'), ('A poison made by mould on grain', 'aflatoxin'), ('Rats and mice', 'rodents')], hero='baraka')
