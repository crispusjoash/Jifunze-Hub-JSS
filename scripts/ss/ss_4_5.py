"""Grade 9 Social Studies 4.5 World Heritage Sites in Africa (KICD design: 6 lessons)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from scimod import *

ID, TITLE = '4-5', 'World Heritage Sites in Africa'
KIQ = ['Why is it important to conserve the world heritage sites?']
OUT = [('a', 'Identify the selected world heritage sites in Africa'), ('b', 'Examine the importance of the selected world sites in promoting cultural heritage'), ('c', 'Design measures to conserve the selected world heritage sites'), ('d', 'Apply critical thinking skills in conserving heritage sites within the locality'), ('e', 'Value heritage sites in the community')]
GLOSS = [('World heritage site', 'A place of great cultural or natural value that is protected for all humanity by UNESCO.'), ('UNESCO', 'The United Nations Educational, Scientific and Cultural Organization, which names world heritage sites.'), ('Cultural heritage', 'Traditions, buildings and objects passed down from the past.'), ('Natural heritage', 'Special natural places such as parks, falls and forests.'), ('Conservation', 'Protecting a place so that it lasts.'),
         ('Tourism', 'Travelling to visit places for pleasure and learning.'), ('Poaching', 'Illegal hunting of wild animals.'), ('Biodiversity', 'The variety of living things in a place.')]

def notes():
    a = board('Heritage sites in Africa', [
        B('A world heritage site is a place of outstanding value that belongs to all humanity. UNESCO names these sites so that they can be protected. They may be cultural, such as old buildings, or natural, such as parks and waterfalls.', head('What is a world heritage site?'), steps(['outstanding value', 'named by UNESCO', 'cultural sites: buildings, towns', 'natural sites: parks, falls'], 160, 225, dy=80, s=46, colors=[Y, BL, OR, GR]), clear=True),
        B('Selected sites in Africa: the Rock-Hewn Churches of Lalibela in Ethiopia; the Vallee de Mai Nature Reserve in Seychelles; the Serengeti National Park in Tanzania; Robben Island in South Africa; and Victoria Falls on the border of Zambia and Zimbabwe.', head('Selected sites'), TBL([['site', 'country'], ['Rock-Hewn Churches', 'Ethiopia'], ['Vallee de Mai', 'Seychelles'], ['Serengeti', 'Tanzania'], ['Robben Island', 'South Africa'], ['Victoria Falls', 'Zambia / Zimbabwe']], 130, 160, 290, 52, s=26, cws=[560, 560]), clear=True),
    ])
    b = board('Why the sites matter', [
        B('The Rock-Hewn Churches of Lalibela were carved from solid rock more than 800 years ago, and people still worship in them. Robben Island, where Nelson Mandela was held, reminds us of the struggle against apartheid. Both teach us history and show human courage.', head('Cultural sites'), steps(['Lalibela: carved from rock, still used', 'Robben Island: history of apartheid', 'teach history', 'show courage and faith'], 160, 225, dy=80, s=44, colors=[OR, GY, BL, Y]), clear=True),
        B('Natural sites protect nature. The Serengeti has the great wildebeest migration. Vallee de Mai in Seychelles shelters the rare coco de mer palm. Victoria Falls, called Mosi-oa-Tunya, the smoke that thunders, is one of the world\'s largest waterfalls.', head('Natural sites'), steps(['Serengeti: great migration', 'Vallee de Mai: coco de mer palm', 'Victoria Falls: smoke that thunders', 'protect biodiversity'], 160, 225, dy=80, s=44, colors=[GR, PK, BL, Y]), clear=True),
        B('The sites promote culture and bring income. Visitors pay to see them, which creates jobs for guides, hotels and craft makers. They give pride to the country, help us to know and respect different cultures, and are used for education and research.', head('Benefits'), steps(['tourism income and jobs', 'national pride', 'respect for diverse cultures', 'education and research'], 160, 225, dy=80, s=46, colors=[Y, GR, PK, BL]), clear=True),
    ])
    c = board('Conserving the sites', [
        B('Heritage sites face threats: too many visitors, pollution, poaching, wars, climate change, encroachment by farms and buildings, weathering of old stone, and lack of funds for repair.', head('Threats'), steps(['too many visitors; pollution', 'poaching; encroachment', 'wars; climate change', 'weathering; no funds'], 160, 225, dy=80, s=46, colors=[RD, OR, GY, BL]), clear=True),
        B('Measures: set laws and boundaries, train guards and rangers, limit the number of visitors, use fees to repair and protect, educate local people and involve them, restore damaged parts carefully, and work with UNESCO and other partners.', head('Protecting the sites'), steps(['laws and boundaries; guards', 'limit the number of visitors', 'fees pay for repairs', 'involve local people; partners'], 160, 225, dy=80, s=44, colors=[BL, GR, Y, OR]), clear=True),
    ])
    d = board('Heritage near you', [
        B('Every community has heritage: old buildings, sacred places, forests, caves, monuments, museums, songs, dances and stories. Think critically. What is special about it? What threatens it? How can we protect it?', head('Look around you'), steps(['old buildings, sacred places', 'forests, caves, monuments', 'songs, dances, stories', 'what is special? what threatens it?'], 160, 225, dy=80, s=46, colors=[OR, GR, PK, Y]), clear=True),
        B('Ways to conserve local heritage: record its history, keep it clean, report damage, do not write on or remove anything, visit and teach others, form a heritage club, and ask leaders to protect it. Every young person can help.', head('Local action'), steps(['record its history', 'keep it clean; report damage', 'visit and teach others', 'form a heritage club'], 160, 225, dy=80, s=46, colors=[BL, GR, Y, PK]), clear=True),
    ])
    e = board('Value your heritage', [
        B('Heritage shows who we are and where we come from. It belongs to us and to future generations. We value it by respecting it, protecting it and celebrating it through songs, poems and stories about the sites.', head('Why we value it'), steps(['shows who we are', 'belongs to future generations', 'respect and protect it', 'celebrate in songs and poems'], 160, 225, dy=80, s=46, colors=[Y, BL, GR, PK]), clear=True),
    ])
    return {'t1': [a], 't2': [b], 't3': [c], 't4': [d], 't5': [e]}

def practice():
    return {'t1': [MATCH('Match each site to its country', [('Rock-Hewn Churches', 'Ethiopia'), ('Serengeti National Park', 'Tanzania'), ('Robben Island', 'South Africa'), ('Vallee de Mai', 'Seychelles')])],
            't2': [MATCH('Match each site to why it is special', [('Lalibela', 'Churches carved from rock'), ('Robben Island', 'Where Mandela was held; history of apartheid'), ('Serengeti', 'The great wildebeest migration'), ('Victoria Falls', 'The smoke that thunders')])],
            't3': [SORT('Is it a threat or a protection measure?', [('t', 'Threat'), ('m', 'Protection measure')], [('Poaching', 't'), ('Training rangers', 'm'), ('Too many visitors', 't'), ('Limiting visitor numbers', 'm'), ('Building on the site', 't'), ('Using fees to repair', 'm')])],
            't4': [ACT('Local heritage', 'Find a heritage place in your locality.', ['Choose a site, such as a monument or sacred forest.', 'Find out its history and why it is valuable.', 'List its threats and how to protect it.', 'Present to your class.'])],
            't5': [ACT('Heritage poem', 'Compose a song or poem on the importance of heritage sites in Africa.', ['Choose a site.', 'Write four lines about its value.', 'Recite or sing it for the class.'])]}

def revision():
    RV, EX = {}, {}
    RV['t1'] = [Q('What are the selected world heritage sites in Africa?', TB(['Site', 'Country'], ['Rock-Hewn Churches of Lalibela', 'Ethiopia'], ['Vallee de Mai Nature Reserve', 'Seychelles'], ['Serengeti National Park', 'Tanzania'], ['Robben Island', 'South Africa'], ['Victoria Falls', 'Zambia / Zimbabwe']))]
    EX['t1'] = [('Name two world heritage sites in Africa. (2 marks)', 'Serengeti National Park and Victoria Falls.')]
    RV['t2'] = [Q('What is the importance of these sites in promoting cultural heritage?', UL('They teach <b>history</b> and culture.', 'They bring <b>tourism income</b> and jobs.', 'They give <b>national pride</b> and respect for other cultures.', 'They protect <b>biodiversity</b>.'))]
    EX['t2'] = [('Give two reasons why heritage sites are important. (2 marks)', 'They bring income from tourists and teach history.')]
    RV['t3'] = [Q('What measures conserve world heritage sites?', UL('<b>Laws</b> and boundaries; trained guards.', '<b>Limit</b> visitors.', 'Use <b>fees</b> to repair and protect.', '<b>Educate</b> and involve local people; work with UNESCO.'), kiq=True)]
    EX['t3'] = [('State three threats to heritage sites. (3 marks)', 'Poaching, pollution, too many visitors.')]
    RV['t4'] = [Q('How can we conserve heritage sites in our locality?', UL('Record its history.', 'Keep it clean and report damage.', 'Visit and teach others.', 'Form a heritage club; ask leaders to protect it.'))]
    EX['t4'] = [('Suggest one way to conserve a local heritage site. (1 mark)', 'Form a heritage club.')]
    RV['t5'] = [Q('Why do we value heritage sites?', UL('They show <b>who we are</b>.', 'They belong to <b>future generations</b>.', 'We protect and celebrate them.'))]
    EX['t5'] = [('Why should we value heritage? (2 marks)', 'It shows our identity and belongs to future generations.')]
    return RV, EX

def quiz():
    T = [o[1] for o in OUT]; Q_ = {}
    Q_['t1'] = [mcq(T[0], 'The Rock-Hewn Churches are in:', 'Ethiopia', ['Kenya', 'Ghana', 'Egypt']), mcq(T[0], 'Serengeti National Park is in:', 'Tanzania', ['Uganda', 'Namibia', 'Zambia']), mcq(T[0], 'Who names world heritage sites?', 'UNESCO', ['FIFA', 'WHO', 'UNICEF']), tf(T[0], 'Robben Island is in South Africa.', True)]
    Q_['t2'] = [mcq(T[1], 'Victoria Falls is also called:', 'Mosi-oa-Tunya', ['Lake Victoria', 'Mount Kenya', 'Nile Falls']), mcq(T[1], 'Vallee de Mai shelters the:', 'Coco de mer palm', ['Baobab', 'Acacia', 'Mangrove']), tf(T[1], 'Heritage sites bring income from tourism.', True)]
    Q_['t3'] = [mcq(T[2], 'A threat to heritage sites is:', 'Poaching', ['Trained rangers', 'Laws', 'Repair']), mcq(T[2], 'A protection measure is:', 'Limiting visitors', ['Encroachment', 'Pollution', 'War']), tf(T[2], 'Local people should be involved in conserving sites.', True)]
    Q_['t4'] = [mcq(T[3], 'To protect local heritage we should:', 'Keep it clean and report damage', ['Write on it', 'Remove parts', 'Ignore it']), tf(T[3], 'Every community has some heritage.', True)]
    Q_['t5'] = [mcq(T[4], 'Heritage belongs to:', 'Us and future generations', ['Nobody', 'Only tourists', 'Only the past']), tf(T[4], 'We can celebrate heritage with songs and poems.', True)]
    return Q_

def module():
    NT, PR, (RV, EX), QZ = notes(), practice(), revision(), quiz()
    import ssx
    O2, NT, PR, RV, EX, QZ = combine(OUT, NT, PR, RV, EX, QZ, ssx.exts(ID, len(OUT)))
    return assemble(ID, TITLE, KIQ, O2, GLOSS, NT, PR, RV, EX, QZ, [('A place protected for all humanity', 'world heritage site'), ('The body that names heritage sites', 'UNESCO'), ('Illegal hunting of animals', 'poaching'), ('Travelling to visit places', 'tourism')], hero='baraka')
