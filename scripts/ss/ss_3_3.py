"""Grade 9 Social Studies 3.3 Poverty Reduction (KICD design: 6 lessons)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from scimod import *

ID, TITLE = '3-3', 'Poverty Reduction'
KIQ = ['What are the measures taken by African governments to reduce poverty?', 'How does prudent utilisation of resources help to reduce poverty in society?']
OUT = [('a', 'Explain the causes of poverty in Africa'), ('b', 'Examine the effects of overexploitation of natural resources on poverty in Africa'), ('c', 'Apply creative thinking skills to reduce poverty in society'), ('d', 'Recognise the contribution of poverty reduction strategies in society')]
GLOSS = [('Poverty', 'The state of not having enough money, food, shelter, health care and education to live a decent life.'), ('Overexploitation', 'Using a natural resource faster than it can renew itself, until it is used up.'), ('Unemployment', 'Being without a paid job while able and willing to work.'), ('Corruption', 'Misusing a position of power for personal gain.'), ('Sustainable use', 'Using resources in a way that leaves enough for future generations.'),
         ('Social protection', 'Government programmes that help poor and vulnerable people, such as cash transfers.'), ('Income-generating activity', 'A small business or work that earns money.'), ('Poverty reduction', 'Actions that help people to move out of poverty.')]

def notes():
    a = board('Causes of poverty', [
        B('Many people in Africa live in poverty, which means they lack enough money, food, shelter, health care and education to live decent lives. Poverty has many causes, and often several causes act together.', head('What is poverty?'), steps(['not enough money and food', 'poor shelter and health care', 'little education', 'many causes together'], 160, 225, dy=80, s=48, colors=[RD, OR, BL, Y]), clear=True),
        B('Economic causes: unemployment and low incomes, depending on rain-fed farming that fails in droughts, low prices for raw materials, and debt. Social causes: poor health, little education, and rapid population growth that outpaces resources.', head('Economic and social causes'), steps(['unemployment and low incomes', 'drought and rain-fed farming', 'debt and low raw material prices', 'poor health, little education'], 160, 225, dy=80, s=44, colors=[RD, OR, PK, BL]), clear=True),
        B('Political causes: corruption, poor governance and wars. Corruption steals money meant for schools, hospitals and roads. Wars and conflict destroy homes and farms and force people to flee. Natural disasters such as floods and drought also push people into poverty.', head('Political and natural causes'), steps(['corruption: stolen public money', 'poor governance', 'wars and conflict', 'floods and drought'], 160, 225, dy=80, s=46, colors=[RD, OR, PK, BL]), clear=True),
    ])
    b = board('Overexploitation and poverty', [
        B('Natural resources such as forests, fish, soil, water and minerals can help to end poverty. But when they are overexploited, used faster than they renew, they run out. People who depend on them then lose their food and income.', head('Using too much'), steps(['forests, fish, soil, water, minerals', 'overexploitation: used up too fast', 'people lose food and income', 'poverty grows'], 160, 225, dy=80, s=46, colors=[GR, RD, OR, PK]), clear=True),
        B('Examples. Cutting too many trees causes soil erosion, drought and loss of firewood. Overfishing empties lakes and leaves fishermen with no catch. Overgrazing and overfarming wear out the soil. Selling raw minerals cheaply may leave a country with little benefit.', head('Examples'), steps(['too many trees cut → erosion, drought', 'overfishing → no catch', 'overgrazing → worn-out land', 'cheap raw minerals → little gain'], 160, 225, dy=80, s=44, colors=[GR, BL, OR, GY]), clear=True),
    ])
    c = board('Reducing poverty', [
        B('Governments in Africa take many measures. They provide free or low-cost education and health care, build roads, schools and water supplies, support farmers with seed and advice, and give cash to poor families through social protection programmes such as Inua Jamii in Kenya.', head('What governments do'), steps(['education and health care', 'roads, schools, water', 'support for farmers', 'social protection: cash transfers'], 160, 225, dy=80, s=44, colors=[BL, GR, OR, Y]), clear=True),
        B('They also create jobs and funds for young people, such as the youth enterprise funds, fight corruption, keep peace, and encourage industries that add value to raw materials. Working together as a continent helps trade and growth.', head('More measures'), steps(['jobs; funds for youth and business', 'fight corruption', 'keep peace and security', 'add value to raw materials'], 160, 225, dy=80, s=44, colors=[GR, RD, BL, Y]), clear=True),
        B('Prudent use of resources reduces poverty. Use water, land and forests wisely, plant trees, farm in ways that protect the soil, recycle waste, and avoid wasting food and energy. Resources last longer, so people have food and income for many years.', head('Use resources wisely'), steps(['use water and land wisely', 'plant trees; protect soil', 'recycle and avoid waste', 'resources last: income lasts'], 160, 225, dy=80, s=46, colors=[BL, GR, OR, Y]), clear=True),
        B('Creative thinking can reduce poverty in your own community. Start a small business, make products from waste, learn a skill, save money in a group, and grow vegetables. Think: what does my community need that I can provide? Share your ideas in class.', head('Think creatively'), steps(['small income-generating activity', 'make products from waste', 'learn a skill; save in a group', 'what does my community need?'], 160, 225, dy=80, s=44, colors=[Y, GR, BL, OR]), clear=True),
    ])
    d = board('Poverty reduction strategies', [
        B('Reducing poverty improves lives and helps whole societies. More children go to school, families are healthier, communities are more peaceful, and the economy grows. Everyone can help: leaders, communities, families and young people.', head('Why it matters'), steps(['more children in school', 'healthier families', 'peaceful communities', 'a stronger economy'], 160, 225, dy=80, s=48, colors=[BL, GR, Y, OR]), clear=True),
        B('Share your message with songs, poems and posters about using resources wisely. Show how saving, working hard and caring for the environment help a community move out of poverty, and support those who are struggling.', head('Spread the message'), steps(['songs and poems', 'posters on wise use of resources', 'save, work hard, care for nature', 'support those who struggle'], 160, 225, dy=80, s=44, colors=[PK, BL, GR, Y]), clear=True),
    ])
    return {'t1': [a], 't2': [b], 't3': [c], 't4': [d]}

def practice():
    return {'t1': [SORT('Is it an economic, social or political cause of poverty?', [('e', 'Economic'), ('s', 'Social'), ('p', 'Political')], [('Unemployment', 'e'), ('Drought and failed crops', 'e'), ('Poor health and little education', 's'), ('Corruption', 'p'), ('War and conflict', 'p'), ('Debt', 'e')])],
            't2': [MATCH('Match each example of overexploitation to its effect', [('Cutting too many trees', 'Soil erosion and drought'), ('Overfishing a lake', 'Empty nets and lost income'), ('Overgrazing land', 'Worn-out soil'), ('Selling raw minerals cheaply', 'Little benefit to the country')])],
            't3': [SORT('Is it a government measure or a creative community idea?', [('g', 'Government measure'), ('c', 'Creative community idea')], [('Free education and health programmes', 'g'), ('Cash transfers to poor families', 'g'), ('Making products from waste to sell', 'c'), ('Saving money in a group', 'c'), ('Building roads and schools', 'g')]),
                   ACT('Poverty reduction idea', 'Think of a creative way to reduce poverty in your community.', ['Identify a need in your community.', 'Think of a small business or skill that could meet it.', 'List the resources you need and use them wisely.', 'Present your idea to the class.'])],
            't4': [SCEN('Wise use of resources', 'A village has a forest that gives firewood and honey. How can it help to reduce poverty over many years?', ('Harvest wisely, replant trees and protect the forest', 'Correct! Sustainable use keeps income going.'), [('Cut all the trees now and sell them', 'The income would end quickly.'), ('Leave the forest and never use it', 'Wise use helps people and nature.')]),
                   ACT('Poster', 'Make a poster on the sustainable use of resources.', ['Choose one resource, such as water or trees.', 'Show three ways to use it wisely.', 'Add a slogan and display it.'])]}

def revision():
    RV, EX = {}, {}
    RV['t1'] = [Q('What are the causes of poverty in Africa?', TB(['Type', 'Causes'], ['Economic', 'Unemployment, low incomes, drought and rain-fed farming, debt'], ['Social', 'Poor health, little education, rapid population growth'], ['Political', 'Corruption, poor governance, wars and conflict'], ['Natural', 'Floods and drought']))]
    EX['t1'] = [('State four causes of poverty in Africa. (4 marks)', 'Unemployment, corruption, drought, war.')]
    RV['t2'] = [Q('What are the effects of overexploitation of natural resources on poverty?', UL('<b>Overexploitation</b> is using a resource faster than it renews.', 'Forests cut: soil erosion and drought. Lakes overfished: no catch. Land overgrazed: worn-out soil.', 'People lose <b>food and income</b>, so poverty grows.'))]
    EX['t2'] = [('Explain how overfishing can lead to poverty. (2 marks)', 'Fish numbers fall, fishermen lose income and food.')]
    RV['t3'] = [Q('What measures reduce poverty, and how does prudent use of resources help?', UL('<b>Governments:</b> education, health care, infrastructure, support for farmers, social protection (e.g. Inua Jamii), youth funds, fighting corruption, keeping peace.', '<b>Prudent use of resources:</b> use water, land and forests wisely, recycle, avoid waste so that income lasts.', '<b>Creative ideas:</b> small businesses, products from waste, saving in groups.'), kiq=True)]
    EX['t3'] = [('Give three measures African governments take to reduce poverty. (3 marks)', 'Free education, support for farmers, cash transfers.')]
    RV['t4'] = [Q('Why are poverty reduction strategies important?', UL('More children in <b>school</b>, healthier families.', '<b>Peaceful</b> communities and a stronger <b>economy</b>.', 'Everyone can help: leaders, communities, families and youth.'))]
    EX['t4'] = [('State two benefits of reducing poverty. (2 marks)', 'More children go to school; the economy grows.')]
    return RV, EX

def quiz():
    T = [o[1] for o in OUT]; Q_ = {}
    Q_['t1'] = [mcq(T[0], 'Which is a cause of poverty?', 'Unemployment', ['Good schools', 'Clean water', 'Peace']), mcq(T[0], 'Corruption is:', 'Misusing power for personal gain', ['Hard work', 'Paying taxes', 'Giving gifts']), mcq(T[0], 'Drought causes poverty by:', 'Destroying crops', ['Raising incomes', 'Building roads', 'Creating jobs']), tf(T[0], 'War and conflict can cause poverty.', True)]
    Q_['t2'] = [mcq(T[1], 'Overexploitation means:', 'Using a resource faster than it renews', ['Saving resources', 'Planting trees', 'Selling fruits']), mcq(T[1], 'Overfishing leads to:', 'Empty nets and lost income', ['More fish', 'More jobs always', 'Cleaner lakes']), tf(T[1], 'Cutting too many trees can cause soil erosion.', True)]
    Q_['t3'] = [mcq(T[2], 'Inua Jamii is a Kenyan:', 'Social protection programme', ['Sports club', 'Airline', 'Newspaper']), mcq(T[2], 'Which helps reduce poverty?', 'Using resources wisely', ['Wasting resources', 'Corruption', 'War']), mcq(T[2], 'A creative way to earn income is to:', 'Start a small business', ['Do nothing', 'Beg only', 'Wait for rain']), tf(T[2], 'Saving money in a group can help reduce poverty.', True)]
    Q_['t4'] = [mcq(T[3], 'Reducing poverty helps:', 'Children go to school', ['Increase hunger', 'Close hospitals', 'Stop roads']), tf(T[3], 'Everyone can help reduce poverty.', True)]
    return Q_

def module():
    NT, PR, (RV, EX), QZ = notes(), practice(), revision(), quiz()
    import ssx
    O2, NT, PR, RV, EX, QZ = combine(OUT, NT, PR, RV, EX, QZ, ssx.exts(ID, len(OUT)))
    return assemble(ID, TITLE, KIQ, O2, GLOSS, NT, PR, RV, EX, QZ, [('Not having enough to live a decent life', 'poverty'), ('Using a resource faster than it renews', 'overexploitation'), ('Misusing power for personal gain', 'corruption'), ('Being without a job', 'unemployment')], hero='amani')
