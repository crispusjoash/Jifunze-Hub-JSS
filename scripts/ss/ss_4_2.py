"""Grade 9 Social Studies 4.2 Internal Land Forming Processes (KICD design: 8 lessons)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from scimod import *

ID, TITLE = '4-2', 'Internal Land Forming Processes'
KIQ = ['How do landforms influence human activities?']
OUT = [('a', 'Explore the types and causes of earth movements in the environment'), ('b', 'Explain the theories of continental drift and plate tectonics in the formation of continents'), ('c', 'Illustrate the formation of selected features due to faulting in the environment'), ('d', 'Explain the effects of faulting to human activities'), ('e', 'Recognise internal land forming processes in shaping the landscape and their influence on human activities')]
GLOSS = [('Earth movement', 'The movement of the rocks of the earth\'s crust, upward, downward or sideways.'), ('Fault', 'A crack in the earth\'s crust along which rocks have moved.'), ('Plate tectonics', 'The theory that the crust is broken into plates that slowly move.'), ('Continental drift', 'The idea that the continents were once joined and have drifted apart.'), ('Rift valley', 'A long, deep valley between two faults, formed when land sinks.'),
         ('Block mountain', 'A mountain formed when land between two faults is pushed up.'), ('Tension', 'A force that pulls rocks apart.'), ('Compression', 'A force that pushes rocks together.')]

def sect(ox, oy, kind):
    """a side view of faulting: kind = 'rift' or 'block'"""
    L = []
    if kind == 'rift':
        L += [PG([(ox, oy - 140), (ox + 250, oy - 140), (ox + 350, oy - 40), (ox + 650, oy - 40), (ox + 750, oy - 140), (ox + 1000, oy - 140), (ox + 1000, oy), (ox, oy)], OR, fill='orange')]
        L += [LN((ox + 250, oy - 140), (ox + 350, oy - 40), RD, width=4), LN((ox + 750, oy - 140), (ox + 650, oy - 40), RD, width=4)]
        L += [W('fault', ox + 190, oy - 160, s=26, c=RD, k='center'), W('fault', ox + 810, oy - 160, s=26, c=RD, k='center'), W('rift valley', ox + 500, oy - 60, s=30, c=BL, k='center')]
    else:
        L += [PG([(ox, oy - 60), (ox + 250, oy - 60), (ox + 350, oy - 180), (ox + 650, oy - 180), (ox + 750, oy - 60), (ox + 1000, oy - 60), (ox + 1000, oy), (ox, oy)], OR, fill='orange')]
        L += [LN((ox + 250, oy - 60), (ox + 350, oy - 180), RD, width=4), LN((ox + 750, oy - 60), (ox + 650, oy - 180), RD, width=4)]
        L += [W('fault', ox + 190, oy - 80, s=26, c=RD, k='center'), W('fault', ox + 810, oy - 80, s=26, c=RD, k='center'), W('block mountain', ox + 500, oy - 200, s=30, c=BL, k='center')]
    return L

def notes():
    a = board('Earth movements', [
        B('The earth\'s crust is not still. Rocks move slowly upward, downward and sideways. These earth movements are caused by forces deep inside the earth, such as heat and pressure from molten rock, and the slow movement of large pieces of the crust.', head('The moving crust'), steps(['rocks move up, down, sideways', 'forces deep inside the earth', 'heat and pressure', 'moving pieces of the crust'], 160, 225, dy=80, s=46, colors=[OR, RD, OR, BL]), clear=True),
        B('There are two main types. Vertical movements lift or lower the land and form plateaus, rift valleys and block mountains. Horizontal movements push rocks together by compression or pull them apart by tension, and form folds and faults.', head('Types of movement'), TBL([['force', 'result'], ['compression', 'folds, fold mountains'], ['tension', 'faults, rift valleys'], ['upward / downward', 'plateaus, block mountains']], 150, 190, 290, 66, s=30, cws=[420, 700]), clear=True),
    ])
    b = board('Continental drift and plate tectonics', [
        B('Long ago the continents were joined as one huge land called Pangaea. In 1912 Alfred Wegener suggested that the continents have drifted apart. Evidence includes the fit of the coasts of Africa and South America and the same fossils on different continents.', head('Continental drift'), steps(['one huge land: Pangaea', 'Wegener, 1912', 'coasts fit like a jigsaw', 'same fossils in different continents'], 160, 225, dy=80, s=46, colors=[BL, Y, GR, OR]), clear=True),
        B('Plate tectonics explains how. The crust is broken into large pieces called plates that float on hot, soft rock below and move a few centimetres a year. Where plates move apart, move together or slide past each other, we find faults, volcanoes, earthquakes and mountains.', head('Plate tectonics'), steps(['crust broken into plates', 'plates float on hot soft rock', 'move a few cm a year', 'faults, volcanoes, earthquakes'], 160, 225, dy=80, s=44, colors=[OR, OR, BL, RD]), clear=True),
    ])
    c = board('Faulting', [
        B('A fault is a crack in the earth\'s crust along which rocks have moved. Faulting happens when tension pulls rocks apart or compression pushes them together until they break. Parallel faults can raise or lower blocks of land.', head('What is a fault?'), steps(['a crack in the crust', 'rocks move along it', 'tension pulls apart', 'compression pushes together'], 160, 225, dy=80, s=46, colors=[RD, OR, BL, OR]), clear=True),
        B('A rift valley forms when the land between two parallel faults sinks, or the land on both sides is lifted. The Great Rift Valley runs through Kenya, from Lake Turkana in the north to Lake Magadi in the south, with steep walls called escarpments.', head('Rift valley'), *sect(150, 470, 'rift'), clear=True),
        B('A block mountain forms when the land between two faults is pushed up, or the land on both sides sinks. Examples are the Ruwenzori Mountains in Uganda and the Taita Hills in Kenya. Block mountains have steep sides and flat tops.', head('Block mountain'), *sect(150, 470, 'block'), clear=True),
    ])
    d = board('Effects of faulting', [
        B('Faulting benefits people. Rift valleys have fertile soils from volcanoes, lakes for fishing, soda ash at Lake Magadi, hot springs and geothermal power at Olkaria, tourism sites and water. Block mountains collect rain and give water to rivers.', head('Benefits'), steps(['fertile volcanic soils', 'lakes: fishing and soda ash', 'geothermal power at Olkaria', 'tourism and rain on mountains'], 160, 225, dy=80, s=44, colors=[GR, BL, OR, Y]), clear=True),
        B('Faulting can also cause harm. Earthquakes can destroy buildings and roads and kill people. Steep escarpments make roads and railways hard to build. Landslides, rockfalls and flooding can follow. Dry land in some valleys makes farming hard.', head('Dangers'), steps(['earthquakes: damage and deaths', 'steep escarpments block transport', 'landslides and rockfalls', 'dry land in some valleys'], 160, 225, dy=80, s=44, colors=[RD, OR, OR, Y]), clear=True),
        B('To reduce the dangers, people build earthquake-resistant buildings, avoid building near faults, set up warning systems and teach what to do in an earthquake: drop, cover and hold on. Posters can spread this message in the community.', head('Staying safe'), steps(['earthquake-resistant buildings', 'do not build on faults', 'warning systems', 'drop, cover and hold on'], 160, 225, dy=80, s=46, colors=[BL, GR, OR, Y]), clear=True),
    ])
    e = board('Landforms and people', [
        B('Internal processes shape the landscape: folding makes fold mountains, faulting makes rift valleys and block mountains, and volcanic activity makes volcanoes. These landforms affect farming, settlement, transport, power and tourism.', head('Shaping the land'), TBL([['process', 'landform'], ['folding', 'fold mountains'], ['faulting', 'rift valley, block mountain'], ['volcanic activity', 'volcanoes, crater lakes']], 150, 190, 290, 66, s=30, cws=[420, 700]), clear=True),
        B('Landforms influence where people live and what they do. Fertile highlands support farming and dense settlement. Lakes support fishing. Mountains attract tourists. Steep land makes transport hard. By understanding the land, people can use it wisely and safely.', head('Influence on people'), steps(['fertile highlands: farming', 'lakes: fishing', 'mountains: tourism', 'steep land: hard transport'], 160, 225, dy=80, s=46, colors=[GR, BL, Y, OR]), clear=True),
    ])
    return {'t1': [a], 't2': [b], 't3': [c], 't4': [d], 't5': [e]}

def practice():
    return {'t1': [SORT('Which force causes it?', [('c', 'Compression'), ('t', 'Tension')], [('Rocks pushed together', 'c'), ('Rocks pulled apart', 't'), ('Folding of rocks', 'c'), ('Faulting that forms a rift valley', 't')])],
            't2': [MATCH('Match each term to its meaning', [('Pangaea', 'The huge land that all continents once formed'), ('Continental drift', 'Continents moving apart over time'), ('Plate tectonics', 'Crust broken into moving plates'), ('Wegener', 'Scientist who proposed continental drift')])],
            't3': [MATCH('Match each landform to how it forms', [('Rift valley', 'Land between two faults sinks'), ('Block mountain', 'Land between two faults is pushed up'), ('Fault', 'A crack along which rocks have moved'), ('Fold mountain', 'Rocks pushed into folds by compression')]),
                   ACT('Draw faulting', 'Sketch how a rift valley or block mountain forms.', ['Draw the layers of rock.', 'Draw two faults and arrows for the movement.', 'Label the fault and the landform.'])],
            't4': [SORT('Is it a benefit or a danger of faulting?', [('b', 'Benefit'), ('d', 'Danger')], [('Geothermal power', 'b'), ('Earthquakes', 'd'), ('Soda ash from lakes', 'b'), ('Landslides', 'd'), ('Fertile soils', 'b'), ('Steep escarpments blocking roads', 'd')]),
                   ACT('Safety poster', 'Make a poster on earthquake awareness.', ['Write drop, cover and hold on.', 'Add pictures of safe actions.', 'Display it in your class.'])],
            't5': [SCEN('A Rift Valley town', 'A town lies in the Rift Valley near a lake and a hot spring. Which activity suits the area?', ('Fishing and geothermal power', 'Correct! Lakes and hot springs are resources.'), [('Skiing', 'There is no snow.'), ('Deep-sea fishing', 'That is not near a lake.')])]}

def revision():
    RV, EX = {}, {}
    RV['t1'] = [Q('What are the types and causes of earth movements?', TB(['Force', 'Result'], ['Compression (pushing together)', 'Folds, fold mountains'], ['Tension (pulling apart)', 'Faults, rift valleys'], ['Upward / downward movement', 'Plateaus, block mountains']), UL('Caused by <b>forces inside the earth</b>: heat, pressure and moving crust.'))]
    EX['t1'] = [('Name two types of earth movement. (2 marks)', 'Vertical and horizontal.')]
    RV['t2'] = [Q('What are the theories of continental drift and plate tectonics?', UL('<b>Continental drift</b>: continents were once joined (Pangaea) and have drifted apart (Wegener, 1912).', 'Evidence: <b>coasts fit</b> and the same <b>fossils</b> on different continents.', '<b>Plate tectonics</b>: the crust is broken into plates that move a few cm a year; faults, volcanoes and earthquakes occur at their edges.'))]
    EX['t2'] = [('Who proposed continental drift? (1 mark)', 'Alfred Wegener.')]
    RV['t3'] = [Q('How are features formed by faulting?', TB(['Feature', 'Formation'], ['Rift valley', 'Land between two faults sinks'], ['Block mountain', 'Land between two faults is pushed up'], ['Escarpment', 'Steep wall along a fault']), UL('Examples: the <b>Great Rift Valley</b> in Kenya; the <b>Ruwenzori</b> block mountains in Uganda.'))]
    EX['t3'] = [('Explain how a rift valley is formed. (3 marks)', 'Tension makes two parallel faults; the land between them sinks.')]
    RV['t4'] = [Q('What are the effects of faulting on human activities?', TB(['Benefits', 'Dangers'], ['Fertile soils', 'Earthquakes'], ['Lakes: fishing, soda ash', 'Landslides'], ['Geothermal power', 'Steep land hard for transport'], ['Tourism', 'Dry land in some valleys']))]
    EX['t4'] = [('Give two benefits of faulting. (2 marks)', 'Geothermal power and tourism.')]
    RV['t5'] = [Q('How do landforms influence human activities?', UL('Fertile highlands: <b>farming</b> and settlement.', 'Lakes: <b>fishing</b>.', 'Mountains: <b>tourism</b> and rain.', 'Steep land makes <b>transport</b> hard.'), kiq=True)]
    EX['t5'] = [('How do mountains help people? (2 marks)', 'They attract tourists and give water.')]
    return RV, EX

def quiz():
    T = [o[1] for o in OUT]; Q_ = {}
    Q_['t1'] = [mcq(T[0], 'Compression:', 'Pushes rocks together', ['Pulls rocks apart', 'Makes rain', 'Melts ice']), mcq(T[0], 'Earth movements are caused by:', 'Forces inside the earth', ['Wind only', 'Rain only', 'The moon only']), tf(T[0], 'Folding is caused by compression.', True)]
    Q_['t2'] = [mcq(T[1], 'The huge land that once held all continents is called:', 'Pangaea', ['Gondwana Bay', 'Africa', 'Asia']), mcq(T[1], 'Plates move about:', 'A few centimetres a year', ['A kilometre a day', 'Not at all', 'A metre a minute']), tf(T[1], 'The coasts of Africa and South America fit together.', True)]
    Q_['t3'] = [mcq(T[2], 'A rift valley forms when land between two faults:', 'Sinks', ['Rises', 'Burns', 'Melts']), mcq(T[2], 'The Ruwenzori Mountains are:', 'Block mountains', ['Fold mountains', 'Volcanoes', 'Dunes']), mcq(T[2], 'A fault is:', 'A crack along which rocks move', ['A river', 'A lake', 'A plain']), tf(T[2], 'The Great Rift Valley runs through Kenya.', True)]
    Q_['t4'] = [mcq(T[3], 'A danger of faulting is:', 'Earthquakes', ['Fertile soils', 'Geothermal power', 'Tourism']), mcq(T[3], 'Olkaria is known for:', 'Geothermal power', ['Gold', 'Oil', 'Diamonds']), tf(T[3], 'During an earthquake we drop, cover and hold on.', True)]
    Q_['t5'] = [mcq(T[4], 'Lakes in the Rift Valley support:', 'Fishing', ['Skiing', 'Glaciers', 'Deserts']), tf(T[4], 'Landforms influence human activities.', True)]
    return Q_

def module():
    NT, PR, (RV, EX), QZ = notes(), practice(), revision(), quiz()
    import ssx
    O2, NT, PR, RV, EX, QZ = combine(OUT, NT, PR, RV, EX, QZ, ssx.exts(ID, len(OUT)))
    return assemble(ID, TITLE, KIQ, O2, GLOSS, NT, PR, RV, EX, QZ, [('A crack along which rocks have moved', 'fault'), ('Long deep valley between two faults', 'rift valley'), ('Mountain pushed up between two faults', 'block mountain'), ('The theory of moving plates', 'plate tectonics')], hero='amani')
