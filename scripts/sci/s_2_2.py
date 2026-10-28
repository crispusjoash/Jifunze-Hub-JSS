"""Grade 9 Integrated Science 2.2 Nutrition in Animals (KICD design: 16 lessons)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from scimod import *

ID, TITLE = '2-2', 'Nutrition in Animals'
KIQ = ['How do different animals feed?', 'How is food digested in the human body?']
OUT = [('a', 'Outline the modes of nutrition in animals'), ('b', 'Describe the structure and functions of different types of teeth'), ('c', 'Classify animals based on their dentition'), ('d', 'Describe the process of digestion in human beings'), ('e', 'Appreciate that animals have varied modes of nutrition')]
GLOSS = [('Nutrition', 'How an organism gets and uses food.'), ('Holozoic', 'Feeding by taking in solid food and digesting it inside the body.'), ('Parasitic', 'Feeding on or in another living organism, the host, and harming it.'), ('Saprophytic', 'Feeding on dead and decaying matter.'), ('Symbiosis', 'Two different organisms living together so that both benefit.'),
         ('Dentition', 'The type, number and arrangement of teeth in an animal.'), ('Heterodont', 'Having different types of teeth: incisors, canines, premolars and molars.'), ('Digestion', 'Breaking down food into small soluble particles that the body can absorb.'), ('Absorption', 'Passing of digested food into the blood.'), ('Peristalsis', 'Wave-like muscle movements that push food along the gut.')]

def tooth(x=300, y=170):
    return [PG([(x - 70, y), (x + 70, y), (x + 60, y + 90), (x + 30, y + 100), (x, y + 90), (x - 30, y + 100), (x - 60, y + 90)], WH, fill='#f0f0e0'), PG([(x - 60, y + 90), (x + 60, y + 90), (x + 30, y + 250), (x - 30, y + 250)], WH, fill='#e5d3a8'),
            LN((x, y + 40), (x, y + 240), RD, width=5), LN((x - 20, y + 120), (x + 20, y + 120), BL, width=3), LN((x - 120, y + 150), (x + 120, y + 150), GY, width=2)]

def gut(x=420, y=140):
    pts = {'mouth': (x, y), 'oesophagus': (x, y + 62), 'stomach': (x, y + 130), 'small intestine': (x, y + 200), 'large intestine': (x, y + 270), 'anus': (x, y + 335)}
    o = []; ks = list(pts)
    for i, k in enumerate(ks):
        px, py = pts[k]; o.append(OV(px, py, 60 if k in ('stomach', 'small intestine', 'large intestine') else 36, 20 if k not in ('mouth',) else 16, [PK, OR, RD, GR, BL, GY][i]))
        if i: o.append(AR((px, pts[ks[i - 1]][1] + 20), (px, py - 22), GY))
        o.append(W(k, px + 110, py + 8, s=32, c=[PK, OR, RD, GR, BL, GY][i]))
    return o

def notes():
    a = board('Modes of nutrition', [
        B('Animals cannot make their own food, so they must take it in. There are different modes of nutrition: holozoic, parasitic, saprophytic and symbiotic. Each describes how an organism feeds and what it feeds on.', head('Four modes'), steps(['holozoic', 'parasitic', 'saprophytic', 'symbiotic'], 330, 230, dy=80, s=58, colors=[BL, RD, OR, GR]), clear=True),
        B('Holozoic nutrition means taking in solid food and digesting it inside the body. Most animals feed this way: a cow eating grass, a lion hunting, and a human eating a meal. They ingest, digest, absorb, assimilate and egest.', head('Holozoic'), steps(['take in solid food', 'digest it inside the body', 'cow, lion, human'], 200, 240, dy=95, s=52, colors=[BL, GR, OR]), clear=True),
        B('Parasitic nutrition is feeding on or in another living organism, called the host, which is harmed. Tapeworms live in the gut, and ticks and lice live on the skin of animals. Parasites take food from the host and give nothing back.', head('Parasitic'), steps(['feeds on or in a living host', 'the host is harmed', 'tapeworm, tick, louse'], 200, 240, dy=95, s=52, colors=[RD, OR, BL]), clear=True),
        B('Saprophytic nutrition is feeding on dead and decaying matter, as fungi such as mushrooms and moulds do. It returns nutrients to the soil. Symbiosis is two organisms living together, with both benefiting.', head('Saprophytic and symbiosis'), W('SAPROPHYTIC', 330, 210, s=48, c=Y, k='center'), steps(['feeds on dead matter', 'fungi, bacteria'], 330, 290, dy=60, s=36, colors=[OR, GR], k='center'), W('SYMBIOSIS', 950, 210, s=48, c=Y, k='center'), steps(['both benefit', 'ox-pecker and buffalo'], 950, 290, dy=60, s=34, colors=[BL, GR], k='center'), clear=True),
    ])
    b = board('Types of teeth', [
        B('Teeth cut, tear and grind food. There are four types: incisors at the front for cutting, canines for tearing, and premolars and molars at the back for crushing and grinding. Each type has a shape that suits its job.', head('Four types of teeth'), TBL([['tooth', 'shape', 'job'], ['incisor', 'flat, sharp edge', 'cutting'], ['canine', 'pointed', 'tearing'], ['premolar', 'broad, ridges', 'crushing'], ['molar', 'broad, many cusps', 'grinding']], 140, 170, 290, 58, s=34, cws=[270, 400, 380]), clear=True),
        B('A tooth has a crown above the gum, a neck, and root or roots below it. Hard enamel covers the crown. Under it is dentine, and in the middle is the pulp cavity with blood vessels and nerves. Cement holds the root in the jaw.', head('Structure of a tooth'), *tooth(), W('enamel (crown)', 700, 200, s=34, c=WH), W('dentine', 700, 270, s=34, c=OR), W('pulp: nerves, blood', 700, 340, s=34, c=RD), W('root', 700, 420, s=34, c=BL), clear=True),
        B('Look after your teeth. Brush after meals, eat less sugar, and visit a dentist. Sugar and germs make acids that damage enamel and cause tooth decay. Healthy teeth let us chew food well, which starts digestion.', head('Care of teeth'), steps(['brush after meals', 'eat less sugar', 'visit a dentist', 'healthy teeth: good chewing'], 220, 225, dy=80, s=50, colors=[BL, OR, GR, Y]), clear=True),
    ])
    c = board('Dentition', [
        B('Dentition is the type and arrangement of teeth. In homodont animals all the teeth are alike, as in a fish or a snake. In heterodont animals the teeth are of different types, as in dogs, cows and humans.', *TWO('Homodont and heterodont', 'HOMODONT', ['all teeth alike', 'fish, snake'], 'HETERODONT', ['different types of teeth', 'dog, cow, human']), clear=True),
        B('Carnivores eat meat. They have sharp, pointed canines for killing and tearing, and special sharp premolars and molars for shearing flesh, as in lions and dogs. Their incisors are small, and they cannot grind well.', head('Carnivores'), steps(['sharp, pointed canines', 'cutting back teeth', 'tear and shear flesh', 'lion, dog, cat'], 220, 225, dy=80, s=50, colors=[RD, OR, BL, Y]), clear=True),
        B('Herbivores eat plants. They have sharp incisors for cutting grass, a gap called the diastema where canines would be, and broad, ridged premolars and molars for grinding. Cows, goats and zebras are herbivores.', head('Herbivores'), steps(['sharp incisors cut grass', 'gap (diastema), no canines', 'broad, ridged molars grind', 'cow, goat, zebra'], 220, 225, dy=80, s=48, colors=[GR, BL, OR, Y]), clear=True),
        B('Omnivores eat both plants and meat. They have all four types of teeth, in moderate sizes: incisors, canines, premolars and molars. Humans, pigs and baboons are omnivores. The human dental formula is 2, 1, 2, 3 on each side of each jaw.', head('Omnivores'), steps(['all four types of teeth', 'moderate size', 'human, pig, baboon', 'human formula: 2 1 2 3'], 220, 225, dy=80, s=48, colors=[BL, GR, OR, Y]), clear=True),
    ])
    d = board('Digestion in humans', [
        B('Digestion has five stages. Ingestion is taking in food. Digestion is breaking it into small soluble parts. Absorption is moving digested food into the blood. Assimilation is using the food in the body. Egestion is removing the undigested waste.', head('Five stages'), steps(['ingestion: taking in food', 'digestion: breaking it down', 'absorption: into the blood', 'assimilation: using it', 'egestion: removing waste'], 160, 205, dy=62, s=46, colors=[Y, BL, GR, OR, PK]), clear=True),
        B('The alimentary canal is a long tube. Food passes from the mouth through the oesophagus to the stomach, the small intestine and the large intestine, and the waste leaves through the anus. Muscles squeeze it along in waves called peristalsis.', head('The gut'), *gut(), clear=True),
        B('In the mouth teeth chew the food, and saliva starts to digest starch. The stomach churns the food with acid and enzymes that digest protein. In the small intestine, bile, pancreatic juice and intestinal juice finish digestion.', head('Mouth, stomach, small intestine'), steps(['mouth: chewing, saliva digests starch', 'stomach: acid, digests protein', 'small intestine: digestion finished'], 140, 240, dy=95, s=44, colors=[PK, RD, GR]), clear=True),
        B('Absorption takes place mainly in the small intestine, which has finger-like villi with blood vessels to absorb digested food. The large intestine absorbs water. What remains is stored in the rectum and egested through the anus.', head('Absorption and egestion'), steps(['small intestine: villi absorb food', 'large intestine: absorbs water', 'rectum: stores waste', 'anus: egestion'], 160, 225, dy=80, s=46, colors=[GR, BL, OR, GY]), clear=True),
    ])
    e = board('Varied nutrition', [
        B('Animals have many ways of feeding, and each helps keep nature in balance. Herbivores control plants, carnivores control herbivores, parasites control host numbers, and saprophytes recycle dead matter. We should respect all animals.', head('Different ways, one balance'), steps(['herbivores eat plants', 'carnivores control herbivores', 'saprophytes recycle dead matter', 'respect all animals'], 160, 225, dy=80, s=48, colors=[GR, RD, OR, Y]), clear=True),
        B('Care for animals as you study them. Feed pets and farm animals the correct food, keep their teeth and health in good condition, and never harm animals without reason. Animal welfare is part of respecting life.', head('Animal welfare'), steps(['give the right food', 'keep animals healthy', 'never harm them without reason'], 200, 240, dy=95, s=50, colors=[BL, GR, OR]), clear=True),
    ])
    return {'t1': [a], 't2': [b], 't3': [c], 't4': [d], 't5': [e]}

def practice():
    return {'t1': [MATCH('Match each mode of nutrition to its meaning', [('Holozoic', 'Takes in solid food and digests it inside'), ('Parasitic', 'Feeds on a living host and harms it'), ('Saprophytic', 'Feeds on dead and decaying matter'), ('Symbiosis', 'Two organisms living together, both benefit')]),
                   SORT('Which mode of nutrition?', [('h', 'Holozoic'), ('p', 'Parasitic'), ('s', 'Saprophytic')], [('A lion eating a zebra', 'h'), ('A tapeworm in the gut', 'p'), ('A mushroom on a rotting log', 's'), ('A tick on a cow', 'p'), ('A cow eating grass', 'h')])],
            't2': [MATCH('Match each tooth to its job', [('Incisor', 'Cutting'), ('Canine', 'Tearing'), ('Premolar and molar', 'Crushing and grinding')]),
                   ORDER('Put the parts of a tooth in order from the outside to the inside', ['Enamel', 'Dentine', 'Pulp cavity']),
                   ACT('Look at teeth', 'Study the teeth of different animals using charts, skulls or models.', ['Name each type of tooth you can see.', 'Draw a molar and an incisor.', 'Say how each is suited to its job.', 'Say how you can look after your own teeth.'], 'Wash your hands after handling skulls or models.')],
            't3': [SORT('Is the description about a carnivore, herbivore or omnivore?', [('c', 'Carnivore'), ('h', 'Herbivore'), ('o', 'Omnivore')], [('Long pointed canines for tearing flesh', 'c'), ('Broad molars and a gap, no canines', 'h'), ('All four types of teeth', 'o'), ('Dog', 'c'), ('Cow', 'h'), ('Human', 'o')]),
                   SCEN('Which animal?', 'A skull has sharp pointed canines and cutting back teeth. What did the animal eat?', ('Meat, because it is a carnivore', 'Correct! Pointed canines and cutting teeth tear flesh.'), [('Only grass', 'A grass eater has broad grinding molars.'), ('Only fruit', 'The teeth are for tearing flesh.')])],
            't4': [ORDER('Put the parts of the alimentary canal in order', ['Mouth', 'Oesophagus', 'Stomach', 'Small intestine', 'Large intestine', 'Anus']),
                   MATCH('Match each stage of nutrition to what happens', [('Ingestion', 'Taking food in'), ('Digestion', 'Breaking food into soluble parts'), ('Absorption', 'Digested food passes into the blood'), ('Assimilation', 'The body uses the food'), ('Egestion', 'Removing undigested waste')])],
            't5': [SCEN('Dead animal', 'A dead animal on the ground is soon covered by fungi and insects. Which mode of nutrition helps remove it?', ('Saprophytic nutrition, which recycles dead matter', 'Correct! Saprophytes return nutrients to the soil.'), [('Parasitic nutrition', 'Parasites feed on living hosts.'), ('Photosynthesis', 'That is how plants make food.')])]}

def revision():
    RV, EX = {}, {}
    RV['t1'] = [Q('What are the modes of nutrition in animals, and how do animals feed?', TB(['Mode', 'Meaning', 'Example'], ['Holozoic', 'Takes in solid food, digests inside', 'Cow, lion, human'], ['Parasitic', 'Feeds on a living host and harms it', 'Tapeworm, tick, louse'], ['Saprophytic', 'Feeds on dead and decaying matter', 'Mushrooms, moulds'], ['Symbiosis', 'Two organisms live together, both benefit', 'Ox-pecker and buffalo']), kiq=True)]
    EX['t1'] = [('Name four modes of nutrition in animals. (4 marks)', 'Holozoic, parasitic, saprophytic and symbiosis.')]
    RV['t2'] = [Q('What are the structure and functions of the different types of teeth?', TB(['Tooth', 'Job'], ['Incisor', 'Cutting'], ['Canine', 'Tearing'], ['Premolar', 'Crushing'], ['Molar', 'Grinding']), P('A tooth has an <b>enamel</b> crown, <b>dentine</b>, a <b>pulp cavity</b> with nerves and blood vessels, and a <b>root</b> held by cement.'))]
    EX['t2'] = [('State the function of the incisors and the molars. (2 marks)', 'Incisors cut; molars grind.')]
    RV['t3'] = [Q('How are animals classified according to their dentition?', TB(['Group', 'Teeth', 'Examples'], ['Homodont', 'All teeth alike', 'Fish, snake'], ['Heterodont', 'Different types of teeth', 'Dog, cow, human']), TB(['Heterodont group', 'Feature', 'Example'], ['Carnivore', 'Sharp canines and cutting back teeth', 'Lion, dog'], ['Herbivore', 'Sharp incisors, gap, broad molars, no canines', 'Cow, zebra'], ['Omnivore', 'All four types of teeth', 'Human, pig']))]
    EX['t3'] = [('Describe the teeth of a herbivore. (3 marks)', 'Sharp incisors, a gap (diastema) and broad molars for grinding; no canines.')]
    RV['t4'] = [Q('How is food digested in the human body?', DIA('flow', 'Path of food', steps=['Mouth: chewing, saliva digests starch', 'Oesophagus: peristalsis', 'Stomach: acid and enzymes digest protein', 'Small intestine: digestion ends, absorption by villi', 'Large intestine: water absorbed', 'Anus: egestion'], col='o'), P('The five stages are <b>ingestion, digestion, absorption, assimilation and egestion</b>.'), kiq=True)]
    EX['t4'] = [('Name the five stages of nutrition in humans. (5 marks)', 'Ingestion, digestion, absorption, assimilation, egestion.'), ('State where most absorption of food occurs. (1 mark)', 'The small intestine.')]
    RV['t5'] = [Q('Why should we appreciate that animals have varied modes of nutrition?', UL('Each mode plays a part in keeping <b>nature balanced</b>.', 'Saprophytes <b>recycle</b> dead matter; carnivores and herbivores keep numbers in control.', 'We should <b>care for animals</b> and respect life.'))]
    EX['t5'] = [('Give one reason for appreciating different feeding modes. (1 mark)', 'They keep nature in balance.')]
    return RV, EX

def quiz():
    T = [o[1] for o in OUT]; Q_ = {}
    Q_['t1'] = [mcq(T[0], 'A tapeworm shows which mode of nutrition?', 'Parasitic', ['Holozoic', 'Saprophytic', 'Photosynthesis']), mcq(T[0], 'Feeding on dead matter is:', 'Saprophytic', ['Parasitic', 'Holozoic', 'Symbiotic']), mcq(T[0], 'Most animals feed in a way called:', 'Holozoic', ['Parasitic', 'Saprophytic', 'Chemosynthetic']), tf(T[0], 'In a symbiosis both organisms benefit.', True)]
    Q_['t2'] = [mcq(T[1], 'Teeth for tearing flesh are the:', 'Canines', ['Incisors', 'Molars', 'Premolars']), mcq(T[1], 'The hard outer covering of a tooth is:', 'Enamel', ['Dentine', 'Pulp', 'Cement']), mcq(T[1], 'Nerves are found in the:', 'Pulp cavity', ['Enamel', 'Dentine', 'Root only']), tf(T[1], 'Molars are used for grinding.', True)]
    Q_['t3'] = [mcq(T[2], 'A cow is a:', 'Herbivore', ['Carnivore', 'Omnivore', 'Parasite']), mcq(T[2], 'Animals with all teeth alike are:', 'Homodont', ['Heterodont', 'Carnivores', 'Omnivores']), mcq(T[2], 'The gap in herbivores where canines would be is the:', 'Diastema', ['Pulp', 'Enamel', 'Root']), mcq(T[2], 'Which animal is an omnivore?', 'Human', ['Lion', 'Cow', 'Goat']), tf(T[2], 'A carnivore has sharp pointed canines.', True)]
    Q_['t4'] = [mcq(T[3], 'Absorption of food mainly occurs in the:', 'Small intestine', ['Mouth', 'Stomach', 'Anus']), mcq(T[3], 'Saliva starts digesting:', 'Starch', ['Protein', 'Fat', 'Water']), mcq(T[3], 'Waves that push food along the gut are called:', 'Peristalsis', ['Ingestion', 'Egestion', 'Assimilation']), mcq(T[3], 'Removing undigested waste is:', 'Egestion', ['Ingestion', 'Digestion', 'Absorption']), tf(T[3], 'The large intestine absorbs water.', True)]
    Q_['t5'] = [mcq(T[4], 'Saprophytes help nature by:', 'Recycling dead matter', ['Killing hosts', 'Making food with light', 'Stopping decay']), tf(T[4], 'We should care for animals.', True)]
    return Q_

def module():
    NT, PR, (RV, EX), QZ = notes(), practice(), revision(), quiz()
    import scix
    O2, NT, PR, RV, EX, QZ = combine(OUT, NT, PR, RV, EX, QZ, scix.exts(ID, len(OUT)))
    return assemble(ID, TITLE, KIQ, O2, GLOSS, NT, PR, RV, EX, QZ, [('Feeding on dead matter', 'saprophytic'), ('Feeding on a host and harming it', 'parasitic'), ('The type and arrangement of teeth', 'dentition'), ('Hard covering of the tooth crown', 'enamel'), ('Wave-like movement of the gut', 'peristalsis')], hero='amani')
