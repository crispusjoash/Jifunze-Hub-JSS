"""Grade 9 Social Studies 3.4 Population Structure (KICD design: 8 lessons): Kenya and Germany."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from scimod import *

ID, TITLE = '3-4', 'Population Structure'
KIQ = ['Why is the population structure of a country important?']
OUT = [('a', 'Identify sources of population data in a country'), ('b', 'Explain the factors determining population structure in Kenya and Germany'), ('c', 'Construct age-sex population pyramids of developed and developing countries'), ('d', 'Determine the significance of population structure in distribution of national resources in a society'), ('e', 'Appreciate the differences in population structure between developed and developing countries')]
GLOSS = [('Population structure', 'The make-up of a population by age and sex.'), ('Census', 'A count of all the people in a country, usually every ten years.'), ('Age-sex pyramid', 'A graph with horizontal bars showing the numbers of males and females in each age group.'), ('Birth rate', 'The number of babies born each year for every 1 000 people.'), ('Death rate', 'The number of deaths each year for every 1 000 people.'),
         ('Life expectancy', 'The number of years a person is expected to live.'), ('Dependants', 'People who depend on others for support, mainly children and the elderly.'), ('Developing country', 'A country with lower average income and fewer services, such as Kenya.'), ('Developed country', 'A country with high average income and many services, such as Germany.')]

def pyr(cx, ybot, vals, sc, h=22, cm=BL, cf=PK, base_label=True):
    """an age-sex pyramid: vals = % of the population in each age group from the youngest (bottom) up, per sex"""
    o = [LN((cx, ybot + 4), (cx, ybot - len(vals) * h - 6), GY, width=3)]
    for i, v in enumerate(vals):
        y = ybot - (i + 1) * h; w = v * sc
        o += [PG([(cx - 4, y), (cx - 4 - w, y), (cx - 4 - w, y + h - 3), (cx - 4, y + h - 3)], cm, fill='blue'), PG([(cx + 4, y), (cx + 4 + w, y), (cx + 4 + w, y + h - 3), (cx + 4, y + h - 3)], cf, fill='pink')]
    return o + [W('males', cx - 110, ybot + 36, s=28, c=BL, k='center'), W('females', cx + 110, ybot + 36, s=28, c=PK, k='center')]

KENYA = [6, 5.5, 5, 4.5, 4, 3.4, 2.9, 2.4, 1.9, 1.5, 1.2, 0.9, 0.6, 0.4, 0.3]
GERMANY = [2, 2.1, 2.1, 2.2, 2.6, 3.0, 3.1, 3.0, 3.1, 3.7, 3.9, 3.4, 2.7, 2.4, 3.9]
AGES = ['0-4', '5-9', '10-14', '15-19', '20-24', '25-29', '30-34', '35-39', '40-44', '45-49', '50-54', '55-59', '60-64', '65-69', '70+']

def notes():
    a = board('Sources of population data', [
        B('Population structure is the make-up of a population by age and sex. To study it we need population data, which comes from several sources. The most important source is the census, a count of everyone in the country, held every ten years.', head('Population data'), steps(['census: a count of everyone', 'every ten years in Kenya', 'population structure: age and sex'], 160, 240, dy=95, s=50, colors=[BL, GR, OR]), clear=True),
        B('Other sources: registration of births and deaths, which records every birth and death; sample surveys, such as the Kenya Demographic and Health Survey; and records kept by schools, hospitals and local government. In Kenya the Kenya National Bureau of Statistics collects and publishes the data.', head('Other sources'), steps(['birth and death registration', 'sample surveys', 'school and hospital records', 'KNBS publishes the data'], 160, 225, dy=80, s=46, colors=[GR, BL, OR, Y]), clear=True),
    ])
    b = board('Why populations differ', [
        B('Kenya and Germany have very different population structures. Kenya is a developing country with a young population, because many babies are born. Germany is a developed country with an older population, because few babies are born and people live long.', *TWO('Kenya and Germany', 'KENYA', ['many young people', 'high birth rate', 'shorter life expectancy'], 'GERMANY', ['many older people', 'low birth rate', 'long life expectancy'], lc=GR, rc=BL, s=34), clear=True),
        B('Birth rate and death rate matter most. A high birth rate gives many children. A low death rate and long life expectancy give many old people. Health care, nutrition, education and family planning all change these rates.', head('Birth and death'), steps(['birth rate: babies per 1 000', 'death rate: deaths per 1 000', 'life expectancy: years of life', 'health care, nutrition, education'], 160, 225, dy=80, s=46, colors=[GR, RD, BL, Y]), clear=True),
        B('Other factors: migration, when people move in or out of a country, affects the numbers by age. Wars, diseases and famines raise deaths. Culture and religion influence how many children families choose to have. Wealth and the economy also affect family size.', head('More factors'), steps(['migration in and out', 'wars, disease, famine', 'culture and religion', 'wealth and the economy'], 160, 225, dy=80, s=46, colors=[BL, RD, PK, OR]), clear=True),
    ])
    c = board('Age-sex pyramids', [
        B('An age-sex pyramid shows the population by age and sex. The ages are grouped, such as 0 to 4 and 5 to 9, and the youngest are at the bottom. Males are shown by bars on the left and females by bars on the right, and the bar length shows the percentage.', head('How a pyramid works'), steps(['age groups, youngest at the bottom', 'males on the left', 'females on the right', 'bar length: percentage'], 160, 225, dy=80, s=46, colors=[Y, BL, PK, GR]), clear=True),
        B('To draw one, draw a vertical line in the middle. List the age groups up the side. Choose a scale for the percentages. Draw a bar to the left for the males and a bar to the right for the females in each age group, and give it a title.', head('Steps to draw'), steps(['vertical line in the middle', 'age groups up the side', 'choose a scale', 'bars left and right; title'], 160, 225, dy=80, s=46, colors=[BL, GR, OR, Y]), clear=True),
        B('Kenya, a developing country, has a wide base and a narrow top. Many children are born, but fewer people reach old age. This shape is called an expanding pyramid. It shows a young population that is growing fast.', head('Kenya\'s pyramid'), *pyr(450, 450, KENYA, 24), W('wide base: many children', 930, 400, s=34, c=BL, k='center'), W('narrow top: few elderly', 930, 220, s=34, c=PK, k='center'), W('indicative shape', 930, 320, s=28, c=GY, k='center'), clear=True),
        B('Germany, a developed country, has a narrow base and a wide middle and top. Few children are born, and most people live long. The shape is a constricting or narrowing pyramid. It shows an ageing population that grows slowly or even falls.', head('Germany\'s pyramid'), *pyr(450, 450, GERMANY, 24), W('narrow base: few children', 930, 400, s=34, c=BL, k='center'), W('wide top: many elderly', 930, 220, s=34, c=PK, k='center'), W('indicative shape', 930, 320, s=28, c=GY, k='center'), clear=True),
    ])
    d = board('Why population structure matters', [
        B('Population structure helps governments plan. A country with many children needs many schools, teachers, clinics for children and jobs for the youth who will soon grow up. A country with many old people needs more hospitals, pensions and care.', head('Planning'), TBL([['structure', 'needs'], ['many children', 'schools, child health, food'], ['many young adults', 'jobs, housing'], ['many elderly', 'hospitals, pensions, care']], 150, 180, 290, 66, s=30, cws=[420, 700]), clear=True),
        B('The dependency ratio compares dependants with the working-age people who support them. In Kenya there are many dependent children. In Germany there are many dependent elderly. A high ratio puts a big load on workers and on national resources.', head('Dependants'), steps(['dependants: children and elderly', 'workers support dependants', 'high ratio: big load on resources', 'planning must match the structure'], 160, 225, dy=80, s=44, colors=[BL, GR, OR, Y]), clear=True),
        B('Resources must be shared fairly. Population structure shows where to put schools, hospitals, water, roads and jobs. Good planning uses data from the census, so that every group, young and old, women and men, gets the services it needs.', head('Sharing resources'), steps(['use census data for planning', 'put services where people need them', 'every age group served', 'fair and sustainable development'], 160, 225, dy=80, s=44, colors=[BL, GR, OR, Y]), clear=True),
    ])
    e = board('Differences between countries', [
        B('Developed and developing countries differ. Developing countries such as Kenya have high birth rates, a young population and a fast-growing population. Developed countries such as Germany have low birth rates, a longer life expectancy and an ageing population.', head('Compare'), TBL([['', 'Kenya', 'Germany'], ['birth rate', 'high', 'low'], ['life expectancy', 'shorter', 'longer'], ['pyramid', 'wide base', 'narrow base'], ['challenge', 'jobs, schools', 'care for the elderly']], 140, 175, 290, 58, s=28, cws=[330, 380, 380]), clear=True),
        B('Each structure has its own challenges and strengths. Kenya has a young, energetic workforce, which is a chance for development if there are jobs and good schools. Germany has experience and savings, but needs workers and care for the old. We can learn from each other.', head('Learn from each other'), steps(['Kenya: a young workforce', 'needs jobs and good schools', 'Germany: experience, but ageing', 'learn from each other'], 160, 225, dy=80, s=44, colors=[GR, BL, OR, Y]), clear=True),
    ])
    return {'t1': [a], 't2': [b], 't3': [c], 't4': [d], 't5': [e]}

def practice():
    return {'t1': [SORT('Is it a source of population data?', [('y', 'Source of data'), ('n', 'Not a source')], [('Census', 'y'), ('Birth and death registration', 'y'), ('Sample surveys', 'y'), ('A weather forecast', 'n'), ('A football score', 'n')])],
            't2': [SORT('Does the factor raise or lower the number of young people in the population?', [('h', 'More young people'), ('l', 'Fewer young people')], [('High birth rate', 'h'), ('Low birth rate', 'l'), ('Large families favoured by culture', 'h'), ('Strong family planning', 'l'), ('Many babies surviving', 'h')]),
                   MATCH('Match each term to its meaning', [('Birth rate', 'Babies born per 1 000 people each year'), ('Death rate', 'Deaths per 1 000 people each year'), ('Life expectancy', 'Years a person is expected to live'), ('Migration', 'People moving in or out of a country')])],
            't3': [ORDER('Put the steps of drawing an age-sex pyramid in order', ['Draw a vertical line in the middle', 'List the age groups up the side', 'Choose a scale for the percentages', 'Draw bars for males on the left and females on the right', 'Give the pyramid a title']),
                   MATCH('Match each shape to the country type', [('Wide base and narrow top', 'Developing country such as Kenya'), ('Narrow base and wide top', 'Developed country such as Germany'), ('Expanding pyramid', 'A young, fast-growing population'), ('Constricting pyramid', 'An ageing population')]),
                   ACT('Draw a pyramid', 'Draw an age-sex pyramid.', ['Use the data given by your teacher for Kenya or Germany.', 'Draw the axes and age groups, and choose a scale.', 'Draw the bars for males and females.', 'Describe the shape and what it tells about the country.'])],
            't4': [SORT('Which service does the population structure suggest?', [('c', 'Schools and child health'), ('e', 'Hospitals and pensions for the elderly')], [('Many children', 'c'), ('Many elderly people', 'e'), ('A wide base on the pyramid', 'c'), ('A wide top on the pyramid', 'e')]),
                   SCEN('Planning for a town', 'A town has a pyramid with a very wide base. What should the town plan for?', ('More schools, child clinics, and jobs for the growing youth', 'Correct! A wide base means many children who will need services.'), [('Mainly homes for the elderly', 'That fits an older population.'), ('Nothing at all', 'Planning is needed.')])],
            't5': [ACT('Message on population', 'Compose a message on the differences in population structure.', ['List two differences between Kenya and Germany.', 'Say what each country needs for sustainable development.', 'Write a short message or poster to share the lesson.'])]}

def revision():
    RV, EX = {}, {}
    RV['t1'] = [Q('What are the sources of population data in a country?', UL('The <b>census</b>, a count of everyone, held every ten years.', '<b>Birth and death registration</b>.', '<b>Sample surveys</b>, such as the Kenya Demographic and Health Survey.', '<b>Records</b> from schools, hospitals and local government.'), kiq=True)]
    EX['t1'] = [('Name two sources of population data. (2 marks)', 'Census and birth and death registration.')]
    RV['t2'] = [Q('What factors determine the population structure in Kenya and Germany?', TB(['Factor', 'Kenya', 'Germany'], ['Birth rate', 'High', 'Low'], ['Death rate and life expectancy', 'Higher deaths, shorter life', 'Low deaths, long life'], ['Migration, war, disease', 'Affect numbers by age', 'Affect numbers by age'], ['Culture, religion, wealth', 'Larger families', 'Smaller families']))]
    EX['t2'] = [('Give three factors that determine population structure. (3 marks)', 'Birth rate, death rate, migration.')]
    RV['t3'] = [Q('How do we construct and interpret age-sex pyramids?', OL('Draw a vertical line; list age groups up the side (youngest at the bottom).', 'Choose a scale.', '<b>Males on the left</b>, <b>females on the right</b>; bar length = percentage.', 'Give a title.'), TB(['Country', 'Shape', 'Meaning'], ['Kenya (developing)', 'Wide base, narrow top (expanding)', 'Young, fast-growing population'], ['Germany (developed)', 'Narrow base, wide top (constricting)', 'Ageing, slow-growing population']))]
    EX['t3'] = [('Describe the shape of the age-sex pyramid of Kenya. (2 marks)', 'It has a wide base and a narrow top.')]
    RV['t4'] = [Q('What is the significance of population structure in the distribution of national resources?', UL('It shows how many people need <b>schools, hospitals, jobs and housing</b>.', 'The <b>dependency ratio</b> compares dependants with workers.', 'It helps to share resources <b>fairly</b> by age group.'), kiq=True)]
    EX['t4'] = [('Explain why the government needs to know the population structure. (3 marks)', 'To plan schools, hospitals and jobs for each age group and share resources fairly.')]
    RV['t5'] = [Q('What are the differences in population structure between developed and developing countries?', TB(['', 'Developing (Kenya)', 'Developed (Germany)'], ['Birth rate', 'High', 'Low'], ['Life expectancy', 'Shorter', 'Longer'], ['Pyramid', 'Wide base', 'Narrow base'], ['Challenge', 'Jobs and schools', 'Care for the elderly']))]
    EX['t5'] = [('State two differences between Kenya and Germany in population structure. (2 marks)', 'Kenya has a high birth rate and a young population; Germany has a low birth rate and an ageing population.')]
    return RV, EX

def quiz():
    T = [o[1] for o in OUT]; Q_ = {}
    Q_['t1'] = [mcq(T[0], 'A census is:', 'A count of everyone in a country', ['A kind of map', 'A school exam', 'A weather report']), mcq(T[0], 'In Kenya, a census is held every:', 'Ten years', ['Year', 'Month', 'Hundred years']), tf(T[0], 'Registration of births is a source of population data.', True)]
    Q_['t2'] = [mcq(T[1], 'A high birth rate leads to:', 'Many young people', ['Many old people', 'No children', 'A smaller population']), mcq(T[1], 'Life expectancy is:', 'Years a person is expected to live', ['Number of births', 'Number of schools', 'Number of cities']), mcq(T[1], 'Germany has:', 'A low birth rate', ['A very high birth rate', 'No elderly', 'No hospitals']), tf(T[1], 'Migration affects population structure.', True)]
    Q_['t3'] = [mcq(T[2], 'In an age-sex pyramid, males are shown on the:', 'Left', ['Right', 'Top', 'Bottom only']), mcq(T[2], 'Kenya\'s pyramid has a:', 'Wide base', ['Narrow base', 'No base', 'Round shape']), mcq(T[2], 'The youngest age group is at the:', 'Bottom', ['Top', 'Middle', 'Side']), mcq(T[2], 'A constricting pyramid shows:', 'An ageing population', ['A very young population', 'No people', 'A war']), tf(T[2], 'The length of a bar shows the percentage in that age group.', True)]
    Q_['t4'] = [mcq(T[3], 'A country with many children needs more:', 'Schools', ['Pension offices only', 'Nursing homes only', 'Nothing']), mcq(T[3], 'Dependants are mainly:', 'Children and the elderly', ['Workers', 'Teachers', 'Doctors']), tf(T[3], 'Population data helps governments plan.', True)]
    Q_['t5'] = [mcq(T[4], 'Which is a developed country?', 'Germany', ['Kenya', 'Uganda', 'Somalia']), tf(T[4], 'Developed and developing countries face different challenges.', True)]
    return Q_

def module():
    NT, PR, (RV, EX), QZ = notes(), practice(), revision(), quiz()
    import ssx
    O2, NT, PR, RV, EX, QZ = combine(OUT, NT, PR, RV, EX, QZ, ssx.exts(ID, len(OUT)))
    return assemble(ID, TITLE, KIQ, O2, GLOSS, NT, PR, RV, EX, QZ, [('A count of all the people in a country', 'census'), ('A graph of a population by age and sex', 'pyramid'), ('Babies born per 1 000 people', 'birth rate'), ('Years a person is expected to live', 'life expectancy')], hero='baraka')
