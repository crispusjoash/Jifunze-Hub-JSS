"""Grade 9 Social Studies 4.4 Management and Conservation of the Environment (KICD design: 6-8 lessons)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from scimod import *

ID, TITLE = '4-4', 'Management and Conservation of the Environment'
KIQ = ['Why is it important to conserve a degraded environment?']
OUT = [('a', 'Explore factors that lead to degradation of the environment in the community'), ('b', 'Describe the effects of environmental degradation in society'), ('c', 'Design measures to manage and conserve the environment for sustainability'), ('d', 'Apply creative thinking skills in managing and conserving the immediate environment'), ('e', 'Acknowledge the importance of managing and conserving the environment')]
GLOSS = [('Environmental degradation', 'The wearing down or damage of the environment by human activities and natural causes.'), ('Conservation', 'Protecting and using the environment wisely so that it lasts.'), ('Management', 'Controlling how the environment is used so that it is not damaged.'), ('Deforestation', 'The cutting down of forests without replacing them.'), ('Pollution', 'Adding harmful substances to air, water or soil.'),
         ('Afforestation', 'Planting trees where there were none before.'), ('Reforestation', 'Planting trees again in a place where they were cut.'), ('Sustainability', 'Meeting present needs without harming the ability of future generations to meet theirs.')]

def notes():
    a = board('Causes of degradation', [
        B('The environment is the air, water, soil, plants and animals around us. It is degraded when it is damaged or worn down. The causes are both human activities and natural events.', head('A damaged environment'), steps(['air, water, soil, plants, animals', 'degradation: damage and wearing down', 'human causes', 'natural causes'], 160, 225, dy=80, s=46, colors=[GR, BL, RD, OR]), clear=True),
        B('Human causes include deforestation, overgrazing, poor farming, mining and quarrying, building without planning, bush fires, and pollution from factories, vehicles and rubbish. A fast-growing population increases these pressures.', head('Human causes'), steps(['deforestation; bush fires', 'overgrazing; poor farming', 'mining and quarrying', 'pollution and rubbish'], 160, 225, dy=80, s=46, colors=[GR, OR, GY, RD]), clear=True),
        B('Natural causes include floods, droughts, landslides, volcanic eruptions and strong winds. These can wash away soil, kill plants and damage land, especially where people have already cleared the plants that protect the ground.', head('Natural causes'), steps(['floods and landslides', 'drought', 'volcanic eruptions', 'strong winds'], 160, 225, dy=80, s=48, colors=[BL, OR, RD, GY]), clear=True),
    ])
    b = board('Effects of degradation', [
        B('Degradation harms people. Soil erosion and loss of fertility reduce crop yields and cause hunger. Cutting forests reduces rainfall, dries up rivers and springs and removes firewood and timber. Pollution causes diseases.', head('Effects on people'), steps(['soil loss: poor harvests, hunger', 'less rain; rivers dry up', 'pollution causes diseases', 'loss of firewood and timber'], 160, 225, dy=80, s=46, colors=[OR, BL, PK, GR]), clear=True),
        B('Degradation also harms nature and the economy. Animals and plants lose their habitats and some become extinct. Floods and landslides destroy property. Income from farming, fishing and tourism falls, and poverty grows. Climate change gets worse.', head('Effects on nature and the economy'), steps(['loss of habitats and species', 'floods and landslides', 'less income: farming, tourism', 'climate change'], 160, 225, dy=80, s=44, colors=[GR, BL, Y, RD]), clear=True),
    ])
    c = board('Management and conservation', [
        B('Management and conservation are related but different. Management is controlling how the environment is used so that it is not damaged. Conservation is protecting it and using it wisely so that it lasts for future generations.', *TWO('Environment', 'MANAGEMENT', ['control how we use it', 'prevent damage', 'rules and planning'], 'CONSERVATION', ['protect and use wisely', 'repair damage', 'keep it for the future'], lc=BL, rc=GR, s=34), clear=True),
        B('Measures: plant trees, by afforestation and reforestation. Terrace and contour-plough slopes to stop soil erosion. Control grazing and rotate crops. Practise rainwater harvesting and use water wisely. Make laws against pollution and illegal logging.', head('Measures'), steps(['plant trees', 'terraces; contour ploughing', 'control grazing; rotate crops', 'laws against pollution, illegal logging'], 160, 225, dy=80, s=44, colors=[GR, OR, Y, BL]), clear=True),
        B('Keep the environment clean: the three Rs, reduce, reuse and recycle. Use clean energy such as solar and biogas, build planned settlements and protect wetlands, forests and wildlife. Education and community clean-ups spread the message.', head('Clean and green'), steps(['reduce, reuse, recycle', 'solar and biogas', 'protect wetlands and wildlife', 'clean-ups and education'], 160, 225, dy=80, s=46, colors=[GR, Y, BL, PK]), clear=True),
    ])
    d = board('Creative conservation', [
        B('You can conserve your immediate environment, at school and at home. Plant trees and a school garden, make a compost heap, collect rainwater, make useful items from waste, and set up a recycling corner. Work with others and share ideas.', head('Start at school'), steps(['plant trees; school garden', 'compost heap', 'collect rainwater', 'make items from waste'], 160, 225, dy=80, s=46, colors=[GR, OR, BL, Y]), clear=True),
        B('Think creatively. Make posters and slogans, hold clean-up days, start an environment club, and present drama or songs about caring for the environment. Be tolerant and listen to other viewpoints, because everyone sees different solutions.', head('Be creative'), steps(['posters and slogans', 'clean-up days; environment club', 'drama and songs', 'listen to other viewpoints'], 160, 225, dy=80, s=46, colors=[PK, GR, BL, Y]), clear=True),
    ])
    e = board('Why it matters', [
        B('A healthy environment gives us air, water, food, shelter and income. If we manage and conserve it, it will serve future generations too. That is sustainability. It is every person\'s duty to take care of the environment.', head('Our duty'), steps(['air, water, food, shelter', 'income from farming, tourism', 'serves future generations', 'everyone\'s duty'], 160, 225, dy=80, s=46, colors=[BL, GR, Y, OR]), clear=True),
    ])
    return {'t1': [a], 't2': [b], 't3': [c], 't4': [d], 't5': [e]}

def practice():
    return {'t1': [SORT('Is it a human or a natural cause of degradation?', [('h', 'Human cause'), ('n', 'Natural cause')], [('Deforestation', 'h'), ('Landslide', 'n'), ('Overgrazing', 'h'), ('Volcanic eruption', 'n'), ('Factory pollution', 'h'), ('Drought', 'n')])],
            't2': [MATCH('Match each cause to its effect', [('Soil erosion', 'Poor harvests and hunger'), ('Deforestation', 'Less rain and dry rivers'), ('Pollution', 'Diseases'), ('Habitat loss', 'Species can become extinct')])],
            't3': [MATCH('Match each problem to a conservation measure', [('Soil erosion on slopes', 'Terraces and contour ploughing'), ('Forests cut down', 'Afforestation and reforestation'), ('Rubbish', 'Reduce, reuse, recycle'), ('Water shortage', 'Rainwater harvesting')]),
                   SORT('Is it management or conservation?', [('m', 'Management'), ('c', 'Conservation')], [('Rules on how many trees may be cut', 'm'), ('Planting trees to restore a forest', 'c'), ('Planning where factories may be built', 'm'), ('Protecting a wetland', 'c')])],
            't4': [ACT('School project', 'Plan a way to conserve your school environment.', ['Choose a problem, such as litter or bare ground.', 'Think of a creative solution.', 'Plan who does what.', 'Carry it out and share the results.']),
                   SCEN('Bare playground', 'The school playground is bare and the soil is washing away. What would you do?', ('Plant grass and trees and make drainage channels', 'Correct! Plants hold the soil.'), [('Leave it', 'The damage will get worse.'), ('Cut more trees nearby', 'That would worsen erosion.')])],
            't5': [ACT('Slogan', 'Compose a slogan or song on caring for the environment.', ['Choose a message.', 'Make it short and catchy.', 'Perform it for your class.'])]}

def revision():
    RV, EX = {}, {}
    RV['t1'] = [Q('What factors lead to degradation of the environment?', TB(['Type', 'Examples'], ['Human', 'Deforestation, overgrazing, poor farming, mining, bush fires, pollution'], ['Natural', 'Floods, droughts, landslides, volcanic eruptions, strong winds']))]
    EX['t1'] = [('State three human causes of environmental degradation. (3 marks)', 'Deforestation, overgrazing, pollution.')]
    RV['t2'] = [Q('What are the effects of environmental degradation?', UL('Soil loss: <b>poor harvests and hunger</b>.', 'Less rain; <b>rivers dry up</b>.', '<b>Pollution</b> causes diseases.', 'Loss of <b>habitats</b> and species; less income; climate change.'))]
    EX['t2'] = [('Give two effects of deforestation. (2 marks)', 'Soil erosion and less rain.')]
    RV['t3'] = [Q('What measures manage and conserve the environment?', UL('<b>Plant trees</b> (afforestation, reforestation).', '<b>Terraces</b> and contour ploughing.', 'Control grazing; rotate crops.', '<b>Reduce, reuse, recycle</b>; clean energy; laws against pollution.'), TB(['Idea', 'Meaning'], ['Management', 'Controlling how we use the environment'], ['Conservation', 'Protecting and using wisely so it lasts']))]
    EX['t3'] = [('Differentiate management and conservation. (2 marks)', 'Management controls use; conservation protects it for the future.')]
    RV['t4'] = [Q('How can we conserve our immediate environment creatively?', UL('Plant trees and a <b>school garden</b>.', '<b>Compost</b> and collect rainwater.', 'Make items from <b>waste</b>.', 'Posters, drama, songs and <b>clean-ups</b>.'))]
    EX['t4'] = [('Suggest two things your school can do to conserve the environment. (2 marks)', 'Plant trees; start a recycling corner.')]
    RV['t5'] = [Q('Why is it important to conserve a degraded environment?', UL('It gives <b>air, water, food</b> and income.', 'It keeps the land <b>productive</b> for future generations.', 'It is <b>sustainable</b>: everyone\'s duty.'), kiq=True)]
    EX['t5'] = [('Why must we conserve the environment? (2 marks)', 'It supports life and must last for future generations.')]
    return RV, EX

def quiz():
    T = [o[1] for o in OUT]; Q_ = {}
    Q_['t1'] = [mcq(T[0], 'Deforestation is:', 'Cutting down forests without replacing them', ['Planting trees', 'Protecting animals', 'Making rain']), mcq(T[0], 'A natural cause of degradation is:', 'A landslide', ['Overgrazing', 'Pollution', 'Mining']), tf(T[0], 'Bush fires can degrade the environment.', True)]
    Q_['t2'] = [mcq(T[1], 'Soil erosion leads to:', 'Poor harvests', ['Bigger harvests', 'More rain', 'More trees']), mcq(T[1], 'Pollution can cause:', 'Diseases', ['Health', 'Rain', 'Wealth']), tf(T[1], 'Degradation can cause species to become extinct.', True)]
    Q_['t3'] = [mcq(T[2], 'Afforestation means:', 'Planting trees where there were none', ['Cutting trees', 'Burning trees', 'Selling timber']), mcq(T[2], 'Terraces help to:', 'Stop soil erosion', ['Cause floods', 'Pollute', 'Cut trees']), mcq(T[2], 'The three Rs are:', 'Reduce, reuse, recycle', ['Run, read, rest', 'Rain, river, rock', 'Rise, rule, rest']), tf(T[2], 'Conservation means protecting and using the environment wisely.', True)]
    Q_['t4'] = [mcq(T[3], 'A creative school conservation idea is:', 'Starting a school garden', ['Littering', 'Burning rubbish', 'Cutting trees']), tf(T[3], 'Compost made from waste helps the soil.', True)]
    Q_['t5'] = [mcq(T[4], 'Sustainability means:', 'Meeting needs without harming the future', ['Using everything now', 'Doing nothing', 'Selling land']), tf(T[4], 'Caring for the environment is everyone\'s duty.', True)]
    return Q_

def module():
    NT, PR, (RV, EX), QZ = notes(), practice(), revision(), quiz()
    import ssx
    O2, NT, PR, RV, EX, QZ = combine(OUT, NT, PR, RV, EX, QZ, ssx.exts(ID, len(OUT)))
    return assemble(ID, TITLE, KIQ, O2, GLOSS, NT, PR, RV, EX, QZ, [('Cutting down forests without replacing them', 'deforestation'), ('Planting trees where there were none', 'afforestation'), ('Protecting and using wisely so it lasts', 'conservation'), ('Adding harmful substances to air, water or soil', 'pollution')], hero='amani')
