"""Grade 9 Agriculture and Nutrition 3.1 Cleaning Waste Disposal Facilities (KICD design: 9 lessons)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from scimod import *

ID, TITLE = '3-1', 'Cleaning Waste Disposal Facilities'
KIQ = ['How does cleaning waste disposal facilities promote hygiene?']
OUT = [('a', 'Explain the importance of cleaning waste disposal facilities'), ('b', 'Clean waste disposal facilities at household level'), ('c', 'Adopt the use of clean waste disposal facilities at household level')]
GLOSS = [('Waste disposal facility', 'A place or container for getting rid of waste, such as a dustbin, a sink or an open drain.'), ('Dustbin', 'A container with a lid for collecting rubbish.'), ('Drain', 'A channel that carries dirty water away.'), ('Hygiene', 'Keeping clean to stay healthy and prevent disease.'), ('Disinfectant', 'A liquid chemical that kills germs.'),
         ('Protective gear', 'Clothing such as gloves and boots that protect the body from dirt and germs.'), ('Sanitation', 'Keeping places clean and safe to prevent disease, especially by dealing properly with waste.'), ('Vermin', 'Pests such as rats, cockroaches and flies that spread disease.')]

def bin_(x, y, c=GR):
    return [PG([(x - 40, y), (x + 40, y), (x + 32, y + 90), (x - 32, y + 90)], c, fill='#2f6f54'), PG([(x - 46, y - 12), (x + 46, y - 12), (x + 46, y), (x - 46, y)], WH, fill='#9fb6c9'), LN((x - 20, y + 15), (x - 16, y + 80), WH, width=3), LN((x + 20, y + 15), (x + 16, y + 80), WH, width=3)]

def notes():
    a = board('Why clean waste disposal facilities?', [
        B('A waste disposal facility is where we put rubbish and dirty water. Examples at home are a dustbin, a kitchen sink and an open drain. If they are not cleaned, they smell, attract flies, cockroaches and rats, and spread disease.', head('Dustbin, sink, drain'), *bin_(250, 230), W('dustbin', 250, 360, s=34, c=Y, k='center'), steps(['dustbin: rubbish', 'sink: dirty water', 'open drain: waste water'], 640, 240, dy=80, s=42, colors=[GR, BL, OR]), clear=True),
        B('Dirty facilities spread germs that cause diarrhoea, cholera and typhoid, and attract pests that carry disease. Clean ones keep our homes healthy, smell pleasant, and protect the environment. Cleaning is a daily responsibility.', head('Why clean them?'), steps(['no germs: fewer diseases', 'no flies, rats, cockroaches', 'no bad smell', 'clean, healthy environment'], 160, 225, dy=80, s=48, colors=[GR, BL, OR, Y]), clear=True),
    ])
    b = board('How to clean them', [
        B('Get ready. Wear gloves, boots or closed shoes, and an apron. Gather a bucket, brush, soap, clean water, and a disinfectant. Keep children away. Always protect yourself from dirt and germs.', head('Protect yourself'), steps(['gloves, boots, apron', 'bucket, brush, soap, water', 'disinfectant', 'keep children away'], 160, 225, dy=80, s=48, colors=[RD, BL, GR, OR]), clear=True),
        B('Cleaning a dustbin. Empty it into the main collection point. Scrub the inside and outside with soap and water, and rinse. Disinfect, let it dry in the sun, and put it back with a lid on. Wash your hands well afterwards.', head('The dustbin'), steps(['empty the rubbish', 'scrub with soap and water', 'rinse, disinfect, dry in the sun', 'lid on; wash your hands'], 160, 225, dy=80, s=46, colors=[BL, OR, GR, Y]), clear=True),
        B('Cleaning a sink. Remove food bits from the strainer, scrub the sink and tap with soap, and rinse. Pour hot water down the pipe to clear grease. Disinfect and dry.', head('The sink'), steps(['remove food bits', 'scrub sink and tap', 'hot water clears grease', 'disinfect and dry'], 160, 225, dy=80, s=48, colors=[BL, GR, OR, Y]), clear=True),
        B('Cleaning an open drain. Clear out rubbish and mud with a spade or rake and put it in a bin, never into the drain. Scrub, rinse with water, and keep the water flowing so that it does not stand and breed mosquitoes.', head('The open drain'), steps(['clear rubbish and mud', 'put it in a bin, not the drain', 'rinse so that water flows', 'standing water breeds mosquitoes'], 160, 225, dy=80, s=46, colors=[BL, GR, OR, RD]), clear=True),
    ])
    c = board('Keeping facilities clean', [
        B('Make cleaning a habit. Clean the dustbin and sink every day or every week, and the drain regularly. Sort waste, putting food waste, paper and plastic in different containers where possible, and take rubbish to the proper collection point.', head('A clean routine'), steps(['clean on a regular schedule', 'sort the waste', 'use covered containers', 'take rubbish to the collection point'], 160, 225, dy=80, s=46, colors=[BL, GR, OR, Y]), clear=True),
        B('Be responsible. Take the initiative to keep your home, school and neighbourhood clean, share chores fairly, and encourage others. Clean waste disposal facilities promote hygiene and keep our living environment healthy.', head('Take initiative'), steps(['take initiative', 'share the chores', 'encourage others', 'hygiene and a healthy environment'], 160, 225, dy=80, s=48, colors=[Y, BL, GR, OR]), clear=True),
    ])
    return {'t1': [a], 't2': [b], 't3': [c]}

def practice():
    return {'t1': [SORT('Is it a result of dirty or of clean waste facilities?', [('d', 'Dirty facilities'), ('c', 'Clean facilities')], [('Flies and cockroaches', 'd'), ('Cholera and typhoid risk', 'd'), ('Pleasant smell', 'c'), ('Healthy home', 'c'), ('Rats and bad smell', 'd')])],
            't2': [ORDER('Put the steps of cleaning a dustbin in order', ['Put on gloves and boots', 'Empty the rubbish into the collection point', 'Scrub inside and out with soap and water', 'Rinse and disinfect', 'Dry it in the sun and put the lid on']),
                   MATCH('Match each facility to a cleaning job', [('Dustbin', 'Empty, scrub, rinse and disinfect'), ('Sink', 'Remove food bits, scrub, flush with hot water'), ('Open drain', 'Clear rubbish and mud and keep water flowing')]),
                   ACT('Clean a facility', 'Clean a waste disposal facility at school or home.', ['Put on gloves, boots and an apron.', 'Clean the dustbin, sink or drain step by step.', 'Disinfect and let it dry.', 'Wash your hands and report what you did.'], 'Wear gloves and boots and keep children away from dirty drains.')],
            't3': [SCEN('A blocked drain', 'The drain outside your house is full of rubbish and the water is standing. What should you do?', ('Clear the rubbish into a bin, rinse the drain, and keep the water flowing', 'Correct! Standing water breeds mosquitoes.'), [('Leave it', 'It will smell and spread disease.'), ('Throw more rubbish in', 'That makes it worse.')]),
                   ACT('Cleaning plan', 'Make a plan for a clean home.', ['List the facilities in your home.', 'Make a schedule for cleaning them.', 'Agree who does each job and share it fairly.'])]}

def revision():
    RV, EX = {}, {}
    RV['t1'] = [Q('How does cleaning waste disposal facilities promote hygiene?', UL('Dirty facilities attract <b>flies, rats and cockroaches</b> and spread diseases such as cholera and typhoid.', 'Clean facilities prevent <b>disease and smells</b> and give a healthy environment.'), TB(['Facility', 'Example'], ['Dustbin', 'For rubbish'], ['Sink', 'For dirty water'], ['Open drain', 'For waste water']), kiq=True)]
    EX['t1'] = [('Give two reasons for cleaning a dustbin. (2 marks)', 'To prevent smells and pests; to prevent disease.')]
    RV['t2'] = [Q('How do we clean waste disposal facilities?', OL('Wear <b>protective gear</b> (gloves, boots, apron).', '<b>Empty</b> the dustbin; <b>scrub</b> with soap and water; <b>rinse</b> and disinfect.', 'Clean the sink and pour hot water down the pipe.', 'Clear the drain of rubbish and keep water flowing.', 'Wash your hands.'))]
    EX['t2'] = [('Outline how to clean a dustbin. (4 marks)', 'Wear gloves, empty it, scrub with soap and water, rinse, disinfect and dry.')]
    RV['t3'] = [Q('Why should we adopt the use of clean waste disposal facilities?', UL('Clean regularly and <b>sort waste</b>.', 'Take <b>initiative</b> and share chores.', 'It promotes <b>hygiene</b> and a healthy environment.'))]
    EX['t3'] = [('State one way of keeping waste facilities clean. (1 mark)', 'Cleaning them regularly.')]
    return RV, EX

def quiz():
    T = [o[1] for o in OUT]; Q_ = {}
    Q_['t1'] = [mcq(T[0], 'Dirty dustbins attract:', 'Flies and rats', ['Bees only', 'Birds only', 'Nothing']), mcq(T[0], 'A waste disposal facility is a:', 'Dustbin', ['Pillow', 'Book', 'Radio']), mcq(T[0], 'Diseases spread by dirty waste include:', 'Cholera', ['Sunburn', 'Haircuts', 'Hunger only']), tf(T[0], 'Clean facilities promote hygiene.', True)]
    Q_['t2'] = [mcq(T[1], 'Before cleaning we should wear:', 'Gloves and boots', ['Perfume', 'Jewellery', 'Nothing']), mcq(T[1], 'After cleaning we should:', 'Wash our hands', ['Eat at once', 'Skip washing', 'Go swimming']), mcq(T[1], 'Rubbish from a drain should go:', 'Into a bin', ['Back into the drain', 'Into the river', 'On the road']), tf(T[1], 'Standing water breeds mosquitoes.', True)]
    Q_['t3'] = [mcq(T[2], 'A good habit is to:', 'Clean facilities regularly', ['Never clean them', 'Clean only once a year', 'Leave it to others always']), tf(T[2], 'Sharing chores keeps the home clean.', True)]
    return Q_

def module():
    NT, PR, (RV, EX), QZ = notes(), practice(), revision(), quiz()
    import agrix
    O2, NT, PR, RV, EX, QZ = combine(OUT, NT, PR, RV, EX, QZ, agrix.exts(ID, len(OUT)))
    return assemble(ID, TITLE, KIQ, O2, GLOSS, NT, PR, RV, EX, QZ, [('Keeping clean to stay healthy', 'hygiene'), ('A container for rubbish', 'dustbin'), ('A channel for dirty water', 'drain'), ('A liquid that kills germs', 'disinfectant')], hero='baraka')
