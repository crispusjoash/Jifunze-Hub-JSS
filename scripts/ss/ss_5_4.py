"""Grade 9 Social Studies 5.4 Cultural Globalisation (KICD design)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from scimod import *

ID, TITLE = '5-4', 'Cultural Globalisation'
KIQ = ['How can we preserve aspects of cultural globalisation in the community?', 'What are the merits of cultural globalisation?']
OUT = [('a', 'Identify cultural elements and practices that have acquired a global recognition and status'), ('b', 'Examine African cultural practices in promoting a common humanity'), ('c', 'Explore ways of preserving cultural elements that promote global citizenship'), ('d', 'Enumerate factors that promote healthy cultural relationships and global interconnectedness'), ('e', 'Appreciate values and cultural elements which promote responsible global citizenship')]
GLOSS = [('Culture', 'The way of life of a people, including their food, dress, language, music, beliefs and customs.'), ('Globalisation', 'The growing connection of the world\'s countries through trade, travel, media and technology.'), ('Cultural globalisation', 'The spread and sharing of cultural ideas and practices across the world.'), ('Global citizenship', 'Seeing yourself as part of the whole world and acting responsibly towards all people.'), ('Common humanity', 'The belief that all people share the same worth and basic needs.'),
         ('Heritage', 'Traditions and objects passed down from the past.'), ('Kiondo', 'A traditional Kenyan basket woven from sisal, now sold around the world.'), ('Kikoi', 'A colourful woven cloth worn in Kenya and the coast and sold worldwide.')]

def notes():
    a = board('Culture that travels', [
        B('Culture is the way of life of a people: their food, dress, music, language, beliefs and customs. Through trade, travel, television, the internet and sport, cultures meet and share. This is cultural globalisation.', head('Culture shared'), steps(['culture: a way of life', 'trade, travel, media, internet', 'cultures meet and share', 'cultural globalisation'], 160, 225, dy=80, s=48, colors=[Y, BL, GR, OR]), clear=True),
        B('Some Kenyan cultural elements are known around the world. The kiondo, a basket woven from sisal, and the Maasai kikoi are sold in many countries. Safari tourism started in Kenya and its word is used worldwide. Kenyan long-distance running, music and food are admired too.', head('Kenya on the world stage'), steps(['kiondo, a woven basket', 'Maasai kikoi cloth', 'safari: a Swahili word', 'running, music, food'], 160, 225, dy=80, s=46, colors=[OR, RD, GR, Y]), clear=True),
        B('Other African examples. Kente cloth from Ghana, Ethiopian coffee and its coffee ceremony, Swahili as a language, African drumming and dance, masks and carvings, Afrobeat and many other kinds of African music are popular all over the world.', head('Across Africa'), TBL([['element', 'origin'], ['kente cloth', 'Ghana'], ['coffee ceremony', 'Ethiopia'], ['Swahili language', 'East Africa'], ['drumming, dance, music', 'all Africa']], 150, 175, 290, 62, s=30, cws=[480, 640]), clear=True),
    ])
    b = board('Common humanity', [
        B('African cultural practices stress that people belong together. Ubuntu, the idea that I am because we are, teaches that our humanity is shared. Hospitality welcomes visitors. Respect for elders and care for the community strengthen bonds.', head('Ubuntu and sharing'), steps(['ubuntu: I am because we are', 'hospitality for visitors', 'respect for elders', 'care for the community'], 160, 225, dy=80, s=46, colors=[PK, BL, GR, Y]), clear=True),
        B('Sharing food, storytelling, music, festivals and games bring different peoples together. Harambee, the Kenyan spirit of pulling together, shows how people can work as one for a common goal. These practices promote peace and a common humanity.', head('Bringing people together'), steps(['shared meals and stories', 'music, festivals, games', 'harambee: pulling together', 'peace and a common humanity'], 160, 225, dy=80, s=46, colors=[OR, PK, GR, BL]), clear=True),
    ])
    c = board('Preserving culture', [
        B('Cultural globalisation has benefits. Cultures share ideas, food, art and music. Trade in cultural goods gives jobs and income. Tourism earns foreign money. People learn about each other and have less prejudice. These are the merits.', head('Merits'), steps(['sharing ideas, food, art, music', 'jobs and income', 'tourism earns money', 'less prejudice'], 160, 225, dy=80, s=46, colors=[BL, Y, GR, PK]), clear=True),
        B('But some elements may be lost if we copy others and forget our own. So we preserve culture by teaching it in homes and schools, keeping local languages alive, recording stories, songs and skills, holding cultural festivals, supporting artisans and keeping museums.', head('Ways to preserve'), steps(['teach it at home and school', 'keep local languages alive', 'record stories and skills', 'festivals, artisans, museums'], 160, 225, dy=80, s=44, colors=[GR, BL, Y, OR]), clear=True),
        B('Use technology to share your culture too. Make videos, websites and social media posts about your music, food and crafts. Sell crafts fairly, and respect the creators. This helps your culture to be known and to last.', head('Use technology'), steps(['videos and websites', 'share music, food, crafts', 'sell crafts fairly', 'respect the creators'], 160, 225, dy=80, s=46, colors=[BL, Y, GR, PK]), clear=True),
    ])
    d = board('Healthy relationships between cultures', [
        B('Factors that promote healthy relationships between cultures include respect for differences, tolerance, open communication, fair trade, cultural exchange programmes, travel, learning other languages, sport and shared values such as peace and justice.', head('What helps'), steps(['respect and tolerance', 'open communication', 'exchange, travel, languages', 'fair trade, sport, shared values'], 160, 225, dy=80, s=46, colors=[BL, GR, Y, OR]), clear=True),
        B('Global interconnectedness means countries depend on each other. The internet, trade, transport, international organisations and shared problems such as climate change link the world. Good relationships help us solve these problems together.', head('Interconnected world'), steps(['trade and transport', 'internet and media', 'international organisations', 'shared problems; solve together'], 160, 225, dy=80, s=46, colors=[Y, BL, GR, RD]), clear=True),
    ])
    e = board('Responsible global citizens', [
        B('A responsible global citizen respects all cultures, shares their own, protects the environment, takes a stand against discrimination and works for peace and justice. Values such as respect, tolerance, honesty, love and responsibility guide them.', head('Global citizens'), steps(['respect all cultures', 'share their own culture', 'protect the environment', 'work for peace and justice'], 160, 225, dy=80, s=46, colors=[PK, GR, BL, Y]), clear=True),
        B('Be proud of your culture, be curious about others, and share what you value in songs, poems, dress and food. Together we can enjoy the world\'s rich variety and keep it alive for the next generation.', head('Proud and open'), steps(['be proud of your culture', 'be curious about others', 'share and celebrate', 'keep it alive'], 160, 225, dy=80, s=46, colors=[Y, BL, PK, GR]), clear=True),
    ])
    return {'t1': [a], 't2': [b], 't3': [c], 't4': [d], 't5': [e]}

def practice():
    return {'t1': [MATCH('Match each cultural element to its place', [('Kiondo', 'Kenya'), ('Kente cloth', 'Ghana'), ('Coffee ceremony', 'Ethiopia'), ('Safari', 'East Africa')])],
            't2': [MATCH('Match each African practice to its meaning', [('Ubuntu', 'I am because we are'), ('Harambee', 'Pulling together for a common goal'), ('Hospitality', 'Welcoming visitors warmly'), ('Respect for elders', 'Honouring older people')])],
            't3': [SORT('Does it preserve culture or risk losing it?', [('p', 'Preserves culture'), ('r', 'Risks losing culture')], [('Teaching a local language to children', 'p'), ('Recording elders\' stories', 'p'), ('Forgetting local songs and dances', 'r'), ('Holding a cultural festival', 'p'), ('Never speaking your mother tongue', 'r')]),
                   ACT('Cultural showcase', 'Plan a way to share a cultural element with the world.', ['Choose an element, such as a dance or a craft.', 'Make a video, poster or post about it.', 'Say what makes it special.', 'Present it to the class.'])],
            't4': [SORT('Does it help or harm cultural relationships?', [('h', 'Helps'), ('x', 'Harms')], [('Respect for differences', 'h'), ('Making fun of another culture', 'x'), ('Cultural exchange programmes', 'h'), ('Refusing to listen', 'x'), ('Fair trade', 'h')]),
                   ACT('Chart', 'Design a chart on factors that promote healthy cultural relationships.', ['Write five factors.', 'Add a picture for each.', 'Display it.'])],
            't5': [SCEN('A new student', 'A new student from another country joins your class. How can you be a responsible global citizen?', ('Welcome them, learn about their culture and share yours', 'Correct! Respect and sharing build understanding.'), [('Avoid them', 'That excludes them.'), ('Make fun of their accent', 'That is disrespectful.')]),
                   ACT('Song or poem', 'Compose a song or poem about cultures living together.', ['Pick a theme such as unity in diversity.', 'Write four lines.', 'Perform it.'])]}

def revision():
    RV, EX = {}, {}
    RV['t1'] = [Q('Which cultural elements and practices have global recognition?', UL('<b>Kenya</b>: kiondo, Maasai kikoi, safari, running, music, food.', '<b>Ghana</b>: kente cloth. <b>Ethiopia</b>: coffee ceremony.', 'African <b>music, drumming and dance</b>; the Swahili language.'))]
    EX['t1'] = [('Name two Kenyan cultural elements with global recognition. (2 marks)', 'Kiondo and Maasai kikoi.')]
    RV['t2'] = [Q('How do African cultural practices promote a common humanity?', UL('<b>Ubuntu</b>: I am because we are.', '<b>Hospitality</b> and respect for elders.', '<b>Harambee</b>: pulling together.', 'Shared meals, stories, music and festivals.'))]
    EX['t2'] = [('What does ubuntu mean? (2 marks)', 'I am because we are: humanity is shared.')]
    RV['t3'] = [Q('What are the merits of cultural globalisation, and how can we preserve culture?', TB(['Merits', 'Ways to preserve'], ['Share ideas, food, art, music', 'Teach culture at home and school'], ['Jobs and income; tourism', 'Keep local languages alive'], ['Less prejudice', 'Record stories; festivals; museums']), kiq=True)]
    EX['t3'] = [('Give two ways of preserving culture. (2 marks)', 'Teaching it at school and holding festivals.')]
    RV['t4'] = [Q('What factors promote healthy cultural relationships and global interconnectedness?', UL('<b>Respect</b> and tolerance.', 'Open <b>communication</b>.', 'Exchange, travel and learning <b>languages</b>.', '<b>Fair trade</b>, sport and shared values.'))]
    EX['t4'] = [('State two factors that promote healthy cultural relationships. (2 marks)', 'Respect and cultural exchange.')]
    RV['t5'] = [Q('What values promote responsible global citizenship?', UL('<b>Respect</b> and tolerance.', '<b>Honesty</b> and love.', '<b>Responsibility</b> to people and the environment.', 'Pride in your own culture and curiosity about others.'))]
    EX['t5'] = [('Describe a responsible global citizen. (2 marks)', 'Someone who respects all cultures and works for peace.')]
    return RV, EX

def quiz():
    T = [o[1] for o in OUT]; Q_ = {}
    Q_['t1'] = [mcq(T[0], 'A kiondo is a:', 'Woven basket', ['Drum', 'Cloth only', 'Musical song']), mcq(T[0], 'Kente cloth comes from:', 'Ghana', ['Kenya', 'Egypt', 'Chad']), mcq(T[0], 'Cultural globalisation is:', 'The sharing of cultures across the world', ['Ending cultures', 'Closing borders', 'A war']), tf(T[0], 'Safari is a Swahili word used worldwide.', True)]
    Q_['t2'] = [mcq(T[1], 'Ubuntu means:', 'I am because we are', ['Each for self', 'Keep away', 'Be alone']), mcq(T[1], 'Harambee means:', 'Pulling together', ['Pulling apart', 'Running away', 'Hiding']), tf(T[1], 'Hospitality promotes a common humanity.', True)]
    Q_['t3'] = [mcq(T[2], 'A merit of cultural globalisation is:', 'Less prejudice', ['More hatred', 'Less trade', 'Fewer jobs']), mcq(T[2], 'To preserve culture we:', 'Teach it to children', ['Forget it', 'Hide it', 'Ban it']), tf(T[2], 'Recording elders\' stories helps preserve culture.', True)]
    Q_['t4'] = [mcq(T[3], 'A factor for healthy cultural relationships is:', 'Respect for differences', ['Prejudice', 'Isolation', 'Violence']), tf(T[3], 'Countries depend on each other in an interconnected world.', True)]
    Q_['t5'] = [mcq(T[4], 'A responsible global citizen:', 'Respects all cultures', ['Hates others', 'Ignores problems', 'Hides their culture']), tf(T[4], 'We should be proud of our culture and curious about others.', True)]
    return Q_

def module():
    NT, PR, (RV, EX), QZ = notes(), practice(), revision(), quiz()
    import ssx
    O2, NT, PR, RV, EX, QZ = combine(OUT, NT, PR, RV, EX, QZ, ssx.exts(ID, len(OUT)))
    return assemble(ID, TITLE, KIQ, O2, GLOSS, NT, PR, RV, EX, QZ, [('The way of life of a people', 'culture'), ('I am because we are', 'ubuntu'), ('Pulling together for a common goal', 'harambee'), ('The connection of the world\'s countries', 'globalisation')], hero='baraka')
