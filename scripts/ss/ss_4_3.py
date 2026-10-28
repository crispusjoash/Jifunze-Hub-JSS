"""Grade 9 Social Studies 4.3 Multipurpose River Projects in Africa (KICD design: 8 lessons)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from scimod import *

ID, TITLE = '4-3', 'Multipurpose River Projects in Africa'
KIQ = ['How useful are multipurpose river projects in society?']
OUT = [('a', 'Identify selected multipurpose river projects on a map of Africa'), ('b', 'Outline the conditions that led to the establishment of multipurpose river projects along River Tana'), ('c', 'Examine the economic importance of multipurpose river projects in Africa'), ('d', 'Assess challenges facing multipurpose river projects in Africa'), ('e', 'Design solutions to challenges facing multipurpose river projects in Africa'), ('f', 'Recognise the importance of multipurpose river projects in the society')]
GLOSS = [('Multipurpose river project', 'A project that uses a river and its dam for many purposes, such as power, irrigation, water supply and fishing.'), ('Dam', 'A strong wall built across a river to store water.'), ('Hydroelectric power (HEP)', 'Electricity made by the force of falling water.'), ('Irrigation', 'Supplying water to crops by canals, pipes or sprinklers.'), ('Reservoir', 'A lake that forms behind a dam.'),
         ('Siltation', 'The settling of soil and mud in a reservoir.'), ('Catchment', 'The area from which a river collects its water.'), ('Flood control', 'Measures that stop a river from flooding the land.')]

def notes():
    a = board('River projects on the map', [
        B('A multipurpose river project builds a dam across a river and uses the water for several purposes at once: electricity, irrigation, domestic and industrial water, fishing, flood control, transport and tourism.', head('What is it?'), steps(['a dam across a river', 'electricity (HEP)', 'irrigation and water supply', 'fishing, flood control, tourism'], 160, 225, dy=80, s=46, colors=[BL, Y, GR, OR]), clear=True),
        B('Africa has many such projects. The Tana River Projects in Kenya include the Kindaruma, Kamburu, Gitaru, Masinga and Kiambere dams. The Aswan High Dam is on the River Nile in Egypt. Others are Akosombo on the Volta in Ghana and Kariba on the Zambezi.', head('Examples in Africa'), TBL([['project', 'river, country'], ['Tana Projects', 'Tana, Kenya'], ['Aswan High Dam', 'Nile, Egypt'], ['Akosombo', 'Volta, Ghana'], ['Kariba', 'Zambezi, Zambia/Zimbabwe']], 150, 175, 290, 60, s=28, cws=[420, 700]), clear=True),
    ])
    b = board('Why the Tana projects began', [
        B('River Tana is the longest river in Kenya. It starts on the slopes of Mount Kenya and the Aberdare Range and flows to the Indian Ocean. It carries water all year, because it is fed by rain on the highlands.', head('River Tana'), steps(['longest river in Kenya', 'starts at Mount Kenya, Aberdares', 'flows to the Indian Ocean', 'water all year round'], 160, 225, dy=80, s=46, colors=[BL, GR, OR, Y]), clear=True),
        B('Conditions that led to the projects: a steep river valley with falls and rapids to turn turbines, a reliable flow of water, hard rock to hold dams, a place to store water behind the dams, and a need for electricity for homes and industries in a growing country.', head('Favourable conditions'), steps(['steep valley, falls and rapids', 'reliable water flow', 'strong rock for dam walls', 'need for power and water'], 160, 225, dy=80, s=44, colors=[BL, GR, OR, Y]), clear=True),
    ])
    c = board('Economic importance', [
        B('Multipurpose projects bring great benefits. They produce hydroelectric power for homes, industries and export. They supply water for irrigation, which allows farming in dry seasons and areas. They supply water to towns and industries.', head('Benefits'), steps(['hydroelectric power', 'irrigation for farming', 'water for towns and industries', 'fewer power imports'], 160, 225, dy=80, s=46, colors=[Y, GR, BL, OR]), clear=True),
        B('Reservoirs give fish for food and income. Dams control floods and protect farms and homes. Lakes attract tourists and give water sports. Construction and operation create jobs, and roads and towns develop nearby. The Aswan High Dam also lets Egypt farm all year.', head('More benefits'), steps(['fishing in reservoirs', 'flood control', 'tourism and recreation', 'jobs and development'], 160, 225, dy=80, s=46, colors=[BL, GR, Y, OR]), clear=True),
    ])
    d = board('Challenges', [
        B('Multipurpose projects face challenges. Building them is very expensive and often needs loans. Siltation fills reservoirs with mud and reduces their water and power. Droughts reduce river flow. Floods and diseases such as malaria and bilharzia can spread near reservoirs.', head('Challenges'), steps(['very expensive to build', 'siltation fills the reservoir', 'drought reduces flow', 'diseases near reservoirs'], 160, 225, dy=80, s=46, colors=[RD, OR, BL, PK]), clear=True),
        B('Other challenges: people are moved from the land that floods, wildlife habitats are lost, cutting of forests in the catchment increases siltation, and downstream areas may get less water or fish. Disputes can occur over river water between countries.', head('More challenges'), steps(['people displaced', 'loss of habitats', 'deforestation in the catchment', 'disputes over water'], 160, 225, dy=80, s=46, colors=[RD, GR, OR, PK]), clear=True),
    ])
    e = board('Solutions', [
        B('Solutions. Plant trees and protect the catchment to reduce siltation. Dredge reservoirs when needed. Pay fair compensation and resettle people who lose their land. Control diseases by clearing weeds and treating water. Use water wisely through efficient irrigation.', head('Solving the problems'), steps(['plant trees; protect the catchment', 'dredge reservoirs', 'compensate and resettle people', 'control diseases; save water'], 160, 225, dy=80, s=44, colors=[GR, BL, OR, Y]), clear=True),
        B('Governments can seek partners to share the cost, use other sources of power too, such as geothermal, wind and solar, and sign fair agreements with neighbouring countries to share river water. Careful planning protects people and nature.', head('Planning'), steps(['share costs with partners', 'add geothermal, wind, solar', 'fair water-sharing agreements', 'plan to protect people and nature'], 160, 225, dy=80, s=44, colors=[Y, GR, BL, OR]), clear=True),
    ])
    f = board('Why the projects matter', [
        B('Multipurpose river projects are a valuable resource. They give power, water, food, jobs and protection from floods. We should protect the dams and the rivers that feed them, and use their water wisely, so that they serve us for many years.', head('Value to society'), steps(['power, water, food', 'jobs and protection from floods', 'protect the dams and rivers', 'use water wisely'], 160, 225, dy=80, s=46, colors=[Y, BL, GR, OR]), clear=True),
    ])
    return {'t1': [a], 't2': [b], 't3': [c], 't4': [d], 't5': [e], 't6': [f]}

def practice():
    return {'t1': [MATCH('Match each project to its river', [('Tana Projects', 'River Tana'), ('Aswan High Dam', 'River Nile'), ('Akosombo Dam', 'River Volta'), ('Kariba Dam', 'River Zambezi')])],
            't2': [SORT('Is it a favourable condition for a river project?', [('y', 'Favourable'), ('n', 'Not favourable')], [('Steep valley with rapids', 'y'), ('Reliable flow of water', 'y'), ('Strong rock for dam walls', 'y'), ('A dry river bed that stays empty', 'n'), ('No need for power or water', 'n')])],
            't3': [SORT('Which purpose does it show?', [('p', 'Power'), ('w', 'Water and farming'), ('o', 'Other benefits')], [('Hydroelectric power', 'p'), ('Irrigation', 'w'), ('Fishing', 'o'), ('Flood control', 'o'), ('Water for towns', 'w')])],
            't4': [MATCH('Match each challenge to its effect', [('Siltation', 'Reservoir fills with mud'), ('Drought', 'River flow falls'), ('Reservoir diseases', 'Malaria and bilharzia spread'), ('Dam building', 'People are moved from their land')])],
            't5': [MATCH('Match each challenge to a solution', [('Siltation', 'Plant trees in the catchment'), ('People displaced', 'Pay fair compensation and resettle them'), ('High cost', 'Share costs with partners'), ('Water disputes', 'Fair water-sharing agreements')]),
                   ACT('Solutions chart', 'Design solutions to challenges facing river projects.', ['Choose three challenges.', 'Write a solution for each.', 'Share with a resource person or your class.'])],
            't6': [ACT('Importance poster', 'Make a poster on the importance of multipurpose river projects.', ['List five benefits.', 'Add pictures of a dam and its uses.', 'Display it.'])]}

def revision():
    RV, EX = {}, {}
    RV['t1'] = [Q('What are multipurpose river projects, and where are they in Africa?', UL('They use a <b>dam</b> to serve many purposes: power, irrigation, water supply, fishing, flood control.'), TB(['Project', 'River, country'], ['Tana Projects', 'Tana, Kenya'], ['Aswan High Dam', 'Nile, Egypt'], ['Akosombo', 'Volta, Ghana'], ['Kariba', 'Zambezi']))]
    EX['t1'] = [('Name two multipurpose river projects in Africa. (2 marks)', 'Tana Projects and Aswan High Dam.')]
    RV['t2'] = [Q('What conditions led to the River Tana projects?', UL('A <b>steep valley</b> with falls and rapids.', 'A <b>reliable flow</b> of water from the highlands.', '<b>Hard rock</b> for dam walls and a place for a reservoir.', 'The <b>need</b> for power and water.'))]
    EX['t2'] = [('State three conditions that favoured the Tana projects. (3 marks)', 'Steep valley, reliable flow, hard rock.')]
    RV['t3'] = [Q('What is the economic importance of multipurpose river projects?', UL('<b>Hydroelectric power</b>.', '<b>Irrigation</b> and water supply.', '<b>Fishing</b> and tourism.', '<b>Flood control</b>, jobs and development.'), kiq=True)]
    EX['t3'] = [('Give three benefits of the Aswan High Dam. (3 marks)', 'Power, irrigation, flood control.')]
    RV['t4'] = [Q('What challenges face multipurpose river projects?', UL('High <b>cost</b>.', '<b>Siltation</b> of reservoirs.', '<b>Drought</b> reducing flow.', '<b>Diseases</b>, displacement of people, loss of habitats.', 'Water <b>disputes</b>.'))]
    EX['t4'] = [('What is siltation? (2 marks)', 'Soil and mud settling in a reservoir.')]
    RV['t5'] = [Q('What are the solutions to these challenges?', TB(['Challenge', 'Solution'], ['Siltation', 'Plant trees and protect the catchment'], ['Displacement', 'Compensate and resettle'], ['High cost', 'Share costs with partners'], ['Disease', 'Control weeds and treat water'], ['Disputes', 'Fair agreements']))]
    EX['t5'] = [('Suggest two ways of reducing siltation. (2 marks)', 'Plant trees and protect the catchment; dredge the reservoir.')]
    RV['t6'] = [Q('How useful are multipurpose river projects in society?', UL('They give <b>power, water and food</b>.', 'They create <b>jobs</b> and protect from <b>floods</b>.', 'We must protect the rivers and use water wisely.'))]
    EX['t6'] = [('Why should we protect dams and rivers? (2 marks)', 'So that they keep serving people with power and water.')]
    return RV, EX

def quiz():
    T = [o[1] for o in OUT]; Q_ = {}
    Q_['t1'] = [mcq(T[0], 'The Aswan High Dam is on the River:', 'Nile', ['Tana', 'Congo', 'Niger']), mcq(T[0], 'A multipurpose project uses a dam for:', 'Many purposes', ['One purpose only', 'No purpose', 'Decoration']), tf(T[0], 'Kariba Dam is on the Zambezi.', True)]
    Q_['t2'] = [mcq(T[1], 'River Tana starts on:', 'Mount Kenya and the Aberdares', ['Mount Elgon', 'Lake Victoria', 'Taita Hills']), mcq(T[1], 'A favourable condition for a dam is:', 'Strong rock', ['Loose sand', 'No water', 'A flat desert']), tf(T[1], 'Falls and rapids help to turn turbines.', True)]
    Q_['t3'] = [mcq(T[2], 'HEP stands for:', 'Hydroelectric power', ['High energy plan', 'Home electric plan', 'Heavy engine power']), mcq(T[2], 'Irrigation means:', 'Supplying water to crops', ['Cutting trees', 'Building roads', 'Mining']), mcq(T[2], 'Which is a benefit of a dam?', 'Flood control', ['More drought', 'No jobs', 'No power']), tf(T[2], 'Reservoirs can support fishing.', True)]
    Q_['t4'] = [mcq(T[3], 'Siltation is:', 'Mud settling in a reservoir', ['Rain falling', 'A kind of fish', 'A type of dam']), mcq(T[3], 'A disease near reservoirs is:', 'Bilharzia', ['Flu only', 'Measles only', 'Scurvy']), tf(T[3], 'Dam building can force people to move.', True)]
    Q_['t5'] = [mcq(T[4], 'Siltation can be reduced by:', 'Planting trees in the catchment', ['Cutting forests', 'Burning grass', 'Ploughing river banks']), tf(T[4], 'People who lose land should get fair compensation.', True)]
    Q_['t6'] = [mcq(T[5], 'Multipurpose projects give:', 'Power, water and jobs', ['Only noise', 'Only problems', 'Nothing']), tf(T[5], 'We should use river water wisely.', True)]
    return Q_

def module():
    NT, PR, (RV, EX), QZ = notes(), practice(), revision(), quiz()
    import ssx
    O2, NT, PR, RV, EX, QZ = combine(OUT, NT, PR, RV, EX, QZ, ssx.exts(ID, len(OUT)))
    return assemble(ID, TITLE, KIQ, O2, GLOSS, NT, PR, RV, EX, QZ, [('A wall across a river that stores water', 'dam'), ('Supplying water to crops', 'irrigation'), ('Mud settling in a reservoir', 'siltation'), ('Electricity made by falling water', 'hydroelectric power')], hero='baraka')
