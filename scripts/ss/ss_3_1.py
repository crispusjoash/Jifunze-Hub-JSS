"""Grade 9 Social Studies 3.1 Socio-Economic Practices of Early Humans (KICD design: 6 lessons)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from scimod import *

ID, TITLE = '3-1', 'Socio-Economic Practices of Early Humans'
KIQ = ['How do the socio-economic practices of early humans impact on modern society?']
OUT = [('a', 'Describe the socio-economic practices of early humans in Africa during the Stone Age period'), ('b', 'Examine the different types of tools used by early humans during the Stone Age'), ('c', 'Illustrate the tools used by early humans during the Stone Age'), ('d', 'Recognise the socio-economic practices of early humans')]
GLOSS = [('Stone Age', 'The very long period of early human history when people made their tools mainly of stone. It is divided into the Early, Middle and Late Stone Age.'), ('Socio-economic practices', 'The ways people lived together (social) and made a living (economic).'), ('Hunting and gathering', 'Getting food by hunting animals and collecting wild fruits, roots and honey.'), ('Nomadic', 'Moving from place to place in search of food and water.'), ('Artefact', 'An object made by humans long ago, such as a tool.'),
         ('Microlith', 'A very small stone blade used in the Late Stone Age, often fixed in wood or bone.'), ('Archaeologist', 'A scientist who studies the remains of early humans.'), ('Domestication', 'Taming animals and growing plants for human use.')]

def tools(x=130, y=190):
    o = [PG([(x, y + 80), (x + 60, y), (x + 120, y + 40), (x + 90, y + 120), (x + 30, y + 130)], GY, fill='#8a8a7a')]
    o += [PG([(x + 260, y + 130), (x + 300, y), (x + 340, y + 130), (x + 300, y + 160)], GY, fill='#9a9a8a')]
    o += [PG([(x + 480, y + 120), (x + 560, y + 40), (x + 600, y + 80), (x + 540, y + 150)], GY, fill='#8a8a7a')]
    return o + [W('chopper', x + 60, y + 190, s=32, c=Y, k='center'), W('hand axe', x + 300, y + 210, s=32, c=Y, k='center'), W('scraper', x + 540, y + 190, s=32, c=Y, k='center')]

def notes():
    a = board('The Stone Age', [
        B('The Stone Age is the very long period when early people made their tools mainly from stone. It began in Africa more than three million years ago. Africa is called the cradle of humankind, because many of the oldest human remains and tools have been found here.', head('The Stone Age'), steps(['tools made mainly of stone', 'began in Africa, millions of years ago', 'Africa: the cradle of humankind'], 160, 240, dy=95, s=48, colors=[GY, BL, OR]), clear=True),
        B('Scientists divide the Stone Age into three periods: the Early Stone Age, the Middle Stone Age and the Late Stone Age. In Kenya, sites such as Olorgesailie, Koobi Fora, Lake Turkana and Hyrax Hill show how early people lived.', head('Three periods'), steps(['Early Stone Age (oldest)', 'Middle Stone Age', 'Late Stone Age (most recent)', 'Kenyan sites: Olorgesailie, Koobi Fora, Hyrax Hill'], 160, 225, dy=80, s=44, colors=[RD, OR, GR, BL]), clear=True),
        B('Early Stone Age: people lived by hunting small animals, scavenging, and gathering wild fruits, roots and insects. They lived in groups in the open or in caves, moved from place to place, and made simple tools. Later they learned to use and control fire.', head('Early Stone Age'), steps(['hunting, scavenging, gathering', 'lived in small groups', 'nomadic: moved for food and water', 'later: used fire'], 160, 225, dy=80, s=46, colors=[RD, BL, OR, Y]), clear=True),
        B('Middle Stone Age: people made better tools and hunted larger animals in groups. They used fire to cook, keep warm and scare animals, lived in caves and rock shelters, and began to bury their dead and to use colours such as ochre.', head('Middle Stone Age'), steps(['better tools; group hunting', 'fire for cooking, warmth, safety', 'caves and rock shelters', 'burial of the dead; use of ochre'], 160, 225, dy=80, s=44, colors=[OR, Y, BL, PK]), clear=True),
        B('Late Stone Age: people made tiny tools called microliths, bows and arrows, fish hooks and harpoons. They fished, made pottery, painted on rocks, lived in larger groups, and near the end learned to tame animals and grow crops, so some settled in villages.', head('Late Stone Age'), steps(['microliths, bows and arrows', 'fishing; pottery; rock paintings', 'larger groups, villages', 'domesticated animals and crops'], 160, 225, dy=80, s=44, colors=[GR, BL, PK, OR]), clear=True),
    ])
    b = board('Stone Age tools', [
        B('Early Stone Age tools were simple. Choppers were made by knocking flakes off a pebble. Hand axes, made later, were shaped on both sides. They were used for cutting meat, digging roots, chopping wood and breaking bones.', head('Early tools'), *tools(), clear=True),
        B('Middle Stone Age tools were smaller and better shaped. People made flakes, scrapers for cleaning skins, points for spears, and knives. Wooden spears hardened in fire were used for hunting. Bone and wood were also used.', head('Middle tools'), steps(['flakes and knives', 'scrapers for skins', 'stone points on spears', 'fire-hardened wooden spears'], 160, 225, dy=80, s=46, colors=[GY, OR, BL, RD]), clear=True),
        B('Late Stone Age tools were the finest. Microliths were fixed in wood or bone to make arrows, spears and sickles. People used bows and arrows, fish hooks, harpoons, grinding stones for seeds, and made pots and ornaments.', head('Late tools'), steps(['microliths on arrows and sickles', 'bows and arrows', 'hooks and harpoons for fishing', 'grinding stones, pottery'], 160, 225, dy=80, s=44, colors=[GR, OR, BL, Y]), clear=True),
        B('Tools show how people changed. Each period brought better tools that made hunting, gathering and later farming easier. Archaeologists study the tools and bones found at sites, and from them learn how early people lived.', head('What tools tell us'), steps(['better tools each period', 'easier food getting', 'archaeologists study the remains'], 160, 240, dy=95, s=48, colors=[BL, GR, OR]), clear=True),
    ])
    c = board('Drawing Stone Age tools', [
        B('To illustrate a tool, look at a real tool, a picture or a museum display. Draw its outline carefully, and show the shape, the sharp edges and the way it was held. Label each drawing with its name, the period and what it was used for.', head('How to draw'), steps(['observe the tool or its picture', 'draw the outline carefully', 'show sharp edges and shape', 'label: name, period, use'], 160, 225, dy=80, s=46, colors=[BL, GR, OR, Y]), clear=True),
        B('Share your drawings in a group. Compare the tools: how did they change from the Early to the Late Stone Age? Discuss why Africa is regarded as the birthplace of human technology, since the oldest known stone tools were made here.', head('Compare and discuss'), steps(['compare Early, Middle, Late tools', 'tools became smaller and finer', 'Africa: the birthplace of technology', 'oldest tools found here'], 160, 225, dy=80, s=44, colors=[BL, GR, OR, Y]), clear=True),
    ])
    d = board('Early humans and us', [
        B('The practices of early humans still affect us. They learned to control fire, which gave us cooking and warmth. They made tools, which led to the machines we use today. They worked together in groups, shared food and passed on skills, as we do in families and communities.', head('Gifts from the Stone Age'), steps(['fire: cooking and warmth', 'tools: the start of technology', 'cooperation and sharing', 'passing on skills'], 160, 225, dy=80, s=46, colors=[RD, GY, GR, BL]), clear=True),
        B('Farming, pottery, art and burial customs began in the Stone Age. Today we still farm, make pots, paint and respect our ancestors. We should look after the sites where the remains were found, because they are a heritage for all humankind.', head('Heritage'), steps(['farming, pottery, art began then', 'we still use these skills', 'protect Stone Age sites', 'a heritage for all humankind'], 160, 225, dy=80, s=44, colors=[GR, OR, BL, Y]), clear=True),
    ])
    return {'t1': [a], 't2': [b], 't3': [c], 't4': [d]}

def practice():
    return {'t1': [SORT('Which Stone Age period does the practice belong to?', [('e', 'Early'), ('m', 'Middle'), ('l', 'Late')], [('Simple pebble choppers', 'e'), ('Using fire to cook and keep warm', 'm'), ('Burying the dead and using ochre', 'm'), ('Bows and arrows, microliths', 'l'), ('Taming animals and growing crops', 'l'), ('Hunting small animals and scavenging', 'e')]),
                   MATCH('Match each term to its meaning', [('Nomadic', 'Moving from place to place for food and water'), ('Hunting and gathering', 'Getting wild food by hunting and collecting'), ('Archaeologist', 'A scientist who studies early human remains'), ('Domestication', 'Taming animals and growing plants')])],
            't2': [MATCH('Match each tool to what it was used for', [('Chopper', 'Cutting meat and breaking bones'), ('Scraper', 'Cleaning animal skins'), ('Microlith', 'Fixed in wood or bone for arrows and sickles'), ('Harpoon', 'Catching fish'), ('Grinding stone', 'Grinding seeds and grain')]),
                   ORDER('Put the tool periods in order from the oldest', ['Early Stone Age: simple choppers', 'Middle Stone Age: flakes and points', 'Late Stone Age: microliths and bows'])],
            't3': [ACT('Draw Stone Age tools', 'Illustrate Stone Age tools.', ['Look at pictures or a museum display of Stone Age tools.', 'Draw a chopper, a hand axe and a microlith.', 'Label each with its name, period and use.', 'Share your drawings and compare the tools.'], 'Use pencils and blunt tools only.')],
            't4': [SCEN('Why does it matter?', 'A classmate says: "The Stone Age is just old history." What can you say?', ('Fire, tools, farming and sharing began then and still help us today', 'Correct! Early humans laid the base for modern life.'), [('Nothing from then is still used', 'Many practices continue.'), ('Early humans were not clever', 'They invented tools and fire control.')]),
                   ACT('Debate', 'Debate the relevance of early human practices today.', ['List three practices of early humans that we still use.', 'Explain how each helps us today.', 'Say how we can look after Stone Age sites in Kenya.'])]}

def revision():
    RV, EX = {}, {}
    RV['t1'] = [Q('What were the socio-economic practices of early humans in Africa during the Stone Age?', TB(['Period', 'Practices'], ['Early Stone Age', 'Hunting small animals, scavenging, gathering; simple tools; nomadic; later fire'], ['Middle Stone Age', 'Group hunting; fire; caves and rock shelters; burying the dead; ochre'], ['Late Stone Age', 'Microliths, bows and arrows; fishing; pottery; rock paintings; villages; domestication']), kiq=True)]
    EX['t1'] = [('Describe the way of life of people in the Early Stone Age. (4 marks)', 'They hunted, scavenged and gathered; lived in small groups; moved from place to place; made simple stone tools.')]
    RV['t2'] = [Q('What types of tools did early humans use in the Stone Age?', TB(['Period', 'Tools', 'Uses'], ['Early', 'Choppers, hand axes', 'Cutting meat, digging, chopping'], ['Middle', 'Flakes, scrapers, points, fire-hardened spears', 'Skinning, hunting'], ['Late', 'Microliths, bows and arrows, harpoons, grinding stones', 'Hunting, fishing, sickles, grinding grain']))]
    EX['t2'] = [('Name two tools of the Late Stone Age and state their uses. (4 marks)', 'Harpoons for fishing; microliths for arrows and sickles.')]
    RV['t3'] = [Q('How do we illustrate Stone Age tools?', OL('Look at a real tool, picture or museum display.', 'Draw the <b>outline</b> and shape carefully.', 'Label the <b>name, period and use</b>.', 'Compare the tools of the three periods.'), P('Africa is regarded as the <b>birthplace of human technology</b> because the oldest known stone tools were made here.'))]
    EX['t3'] = [('Give one reason why Africa is regarded as the birthplace of human technology. (1 mark)', 'The oldest stone tools were found in Africa.')]
    RV['t4'] = [Q('How do the practices of early humans impact on modern society?', UL('<b>Fire</b> gave us cooking and warmth.', '<b>Tools</b> started technology.', 'Farming, pottery, art and <b>cooperation</b> began in the Stone Age.', 'We should protect Stone Age sites as <b>heritage</b>.'), kiq=True)]
    EX['t4'] = [('State two ways early human practices still affect us. (2 marks)', 'We still use fire and make tools; we still farm and cooperate.')]
    return RV, EX

def quiz():
    T = [o[1] for o in OUT]; Q_ = {}
    Q_['t1'] = [mcq(T[0], 'People in the Stone Age made tools mainly of:', 'Stone', ['Plastic', 'Steel', 'Glass']), mcq(T[0], 'Nomadic people:', 'Move from place to place', ['Live in one house', 'Never travel', 'Build cities']), mcq(T[0], 'Farming began in the:', 'Late Stone Age', ['Early Stone Age', 'Modern times only', 'Last year']), mcq(T[0], 'Microliths belong to the:', 'Late Stone Age', ['Early Stone Age', 'Middle Stone Age', 'Iron Age']), tf(T[0], 'Africa is called the cradle of humankind.', True)]
    Q_['t2'] = [mcq(T[1], 'A chopper was used to:', 'Cut meat and break bones', ['Write', 'Weave cloth', 'Cook rice']), mcq(T[1], 'Harpoons were used for:', 'Fishing', ['Farming', 'Building', 'Painting']), mcq(T[1], 'Scrapers were used to:', 'Clean skins', ['Shoot', 'Fish', 'Dig wells']), tf(T[1], 'Tools became smaller and finer in the Late Stone Age.', True)]
    Q_['t3'] = [mcq(T[2], 'When illustrating a tool we should:', 'Label it', ['Never name it', 'Colour it black only', 'Tear it up']), tf(T[2], 'The oldest known stone tools were made in Africa.', True)]
    Q_['t4'] = [mcq(T[3], 'A practice from the Stone Age that we still use is:', 'Controlling fire', ['Using microchips', 'Flying planes', 'Reading phones']), tf(T[3], 'We should protect Stone Age sites.', True)]
    return Q_

def module():
    NT, PR, (RV, EX), QZ = notes(), practice(), revision(), quiz()
    import ssx
    O2, NT, PR, RV, EX, QZ = combine(OUT, NT, PR, RV, EX, QZ, ssx.exts(ID, len(OUT)))
    return assemble(ID, TITLE, KIQ, O2, GLOSS, NT, PR, RV, EX, QZ, [('The period of stone tools', 'stone age'), ('Moving from place to place for food', 'nomadic'), ('A scientist who studies early remains', 'archaeologist'), ('A tiny stone blade', 'microlith')], hero='baraka')
