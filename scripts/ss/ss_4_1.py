"""Grade 9 Social Studies 4.1 Topographical Maps (KICD design: 8 lessons)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from scimod import *

ID, TITLE = '4-1', 'Topographical Maps'
KIQ = ['Why are topographical maps important?']
OUT = [('a', 'Describe human activities on topographical maps'), ('b', 'Use creative thinking skills to enlarge and reduce parts of topographical maps'), ('c', 'Illustrate cross-sections from topographical maps'), ('d', 'Appreciate representation of human activities on topographical maps')]
GLOSS = [('Topographical map', 'A detailed map showing natural and human-made features of an area, with relief shown by contours.'), ('Contour line', 'A line on a map joining places of the same height above sea level.'), ('Scale', 'The relationship between a distance on the map and the real distance on the ground.'), ('Key', 'A list that explains the symbols used on a map.'), ('Cross-section', 'A side view of the land along a line, drawn to show its height.'),
         ('Enlarge', 'To make a map bigger while keeping its proportions.'), ('Reduce', 'To make a map smaller while keeping its proportions.'), ('Vertical exaggeration', 'Drawing heights on a cross-section bigger than the true scale to make the relief clear.')]

def cross(ox, oy, pts, col=OR):
    return [PG([(ox + x, oy - y) for x, y in pts], col, close=False)]

def notes():
    a = board('Human activities on maps', [
        B('A topographical map shows both natural features such as rivers, hills and forests and human features such as roads, towns and farms. It uses symbols and colours, which are explained in the key, and contour lines to show height.', head('What is on the map?'), steps(['natural: rivers, hills, forests', 'human: roads, towns, farms', 'symbols explained in the key', 'contour lines show height'], 160, 225, dy=80, s=46, colors=[GR, BL, Y, OR]), clear=True),
        B('Human activities appear as symbols. Farming is shown by colours or symbols for crops such as tea, coffee and sugar cane. Settlements are shown by dots or built-up areas. Roads, railways and bridges show transport. Schools, churches, hospitals and mines have their own symbols.', head('Activities and symbols'), TBL([['activity', 'shown by'], ['farming', 'crop symbols'], ['settlement', 'dots, buildings'], ['transport', 'roads, railways'], ['services', 'school, hospital symbols']], 150, 175, 290, 62, s=30, cws=[420, 700]), clear=True),
        B('From the map we can tell what people do in an area. Many roads and buildings show a town. Large farms and plantation symbols show agriculture. A mine symbol shows mining. Topographical maps help in planning roads, farms, settlements and in tourism and defence.', head('Reading the map'), steps(['many buildings and roads: town', 'plantation symbols: farming', 'mine symbol: mining', 'used for planning and tourism'], 160, 225, dy=80, s=44, colors=[BL, GR, GY, Y]), clear=True),
    ])
    b = board('Enlarging and reducing a map', [
        B('To enlarge or reduce part of a map we use a grid of squares. Draw a grid over the part of the map. Then draw a new grid with bigger squares to enlarge, or smaller squares to reduce, and copy the details square by square.', head('The grid method'), steps(['draw a grid over the part of the map', 'draw a new grid: bigger or smaller', 'copy details square by square', 'add title, key and scale'], 160, 225, dy=80, s=46, colors=[BL, GR, OR, Y]), clear=True),
        B('Example: if the original squares are 1 cm, new squares of 2 cm give a map twice as large, and new squares of half a centimetre give a map half the size. The scale must change too: a map twice as large needs a scale that shows each centimetre as half the distance.', head('Changing the scale'), steps(['1 cm squares → 2 cm squares: enlarge', '1 cm squares → 0.5 cm squares: reduce', 'the scale changes with the size', 'keep the shapes in proportion'], 160, 225, dy=80, s=44, colors=[GR, BL, OR, Y]), clear=True),
    ])
    c = board('Cross-sections', [
        B('A cross-section is a side view of the land along a line drawn on the map. It shows how high and low the ground is, and can show where people farm, build and travel. Be creative: label rivers, roads and settlements on it.', head('What is a cross-section?'), steps(['a side view of the land', 'along a line on the map', 'shows high and low ground', 'label human activities'], 160, 225, dy=80, s=46, colors=[BL, GR, OR, Y]), clear=True),
        B('Steps. Draw a straight line across the map between two points and place the edge of a strip of paper along it. Mark each contour line that touches the paper and write its height. On graph paper draw a base line and a vertical scale, then plot each mark and join the points smoothly.', head('Steps to draw'), steps(['draw a line between two points', 'mark contours on a paper edge', 'draw base line and vertical scale', 'plot points and join smoothly'], 160, 225, dy=80, s=44, colors=[BL, GR, OR, Y]), clear=True),
        B('Here is a cross-section: the land rises from a river valley to a hill and drops again. Farms and a village lie on the gentle slope, and a road runs across the valley. Titles, scale and labels make the cross-section complete.', head('An example'), *cross(150, 450, [(0, 30), (100, 40), (200, 60), (300, 120), (400, 190), (500, 250), (600, 280), (700, 220), (800, 140), (900, 70), (1000, 40)]), LN((150, 450), (1150, 450), GY, width=3), W('river valley', 250, 468, s=26, c=BL, k='center'), W('hill', 750, 150, s=28, c=OR, k='center'), W('village', 560, 130, s=28, c=OR, k='center'), W('farms', 340, 230, s=28, c=GR, k='center'), W('base line (sea level)', 1000, 470, s=24, c=GY, k='center'), clear=True),
    ])
    d = board('Why topographical maps matter', [
        B('Topographical maps record where people live and work, so they help us to plan. Governments use them to plan roads, water supplies and settlements. Farmers use them to find land. Tourists and hikers use them to find their way. The army uses them for defence.', head('Uses'), steps(['plan roads, water, settlements', 'farmers find land', 'tourists and hikers find the way', 'defence and security'], 160, 225, dy=80, s=46, colors=[BL, GR, Y, GY]), clear=True),
        B('Learn to read maps and share them. Draw your own sketch maps of your school or area, and display them in a gallery walk, giving your classmates feedback in a kind and honest way.', head('Practise'), steps(['learn to read maps', 'draw sketch maps of your area', 'gallery walk and peer feedback'], 160, 240, dy=95, s=48, colors=[BL, GR, Y]), clear=True),
    ])
    return {'t1': [a], 't2': [b], 't3': [c], 't4': [d]}

def practice():
    return {'t1': [MATCH('Match each human activity to how it appears on a map', [('Farming', 'Crop symbols or colours'), ('Settlement', 'Dots or built-up areas'), ('Transport', 'Roads, railways and bridges'), ('Mining', 'A mine symbol')]),
                   SORT('Is it a natural or a human feature?', [('n', 'Natural feature'), ('h', 'Human feature')], [('River', 'n'), ('Road', 'h'), ('Forest', 'n'), ('School', 'h'), ('Hill', 'n'), ('Railway', 'h')])],
            't2': [ORDER('Put the steps of enlarging a map in order', ['Draw a grid over the part of the map', 'Draw a new grid with bigger squares', 'Copy the details square by square', 'Add a title, key and new scale']),
                   SCEN('Squares', 'The original squares are 1 cm. You draw new 3 cm squares. What have you done?', ('Enlarged the map three times', 'Correct! Bigger squares give a bigger map.'), [('Reduced the map', 'Bigger squares enlarge it.'), ('Changed nothing', 'The size changed.')]),
                   ACT('Enlarge a sketch', 'Enlarge part of a map.', ['Draw a 1 cm grid over a small part of a map.', 'Draw a grid of 2 cm squares.', 'Copy the details across.', 'Display your map to the class.'])],
            't3': [ORDER('Put the steps of drawing a cross-section in order', ['Draw a line between two points', 'Mark the contours on the edge of a strip of paper', 'Draw a base line and a vertical scale', 'Plot the points and join them smoothly']),
                   ACT('Draw a cross-section', 'Draw a cross-section showing human activities.', ['Choose a line on a topographical map.', 'Draw the cross-section.', 'Label farms, roads and settlements.', 'Take a gallery walk and give feedback.'])],
            't4': [SORT('Who would use a topographical map for this?', [('p', 'Planner'), ('t', 'Tourist'), ('f', 'Farmer')], [('Choose the route of a new road', 'p'), ('Find a hiking path', 't'), ('Find suitable land for crops', 'f'), ('Plan a water supply', 'p')])]}

def revision():
    RV, EX = {}, {}
    RV['t1'] = [Q('How are human activities shown on topographical maps?', TB(['Activity', 'Shown by'], ['Farming', 'Crop symbols or colours'], ['Settlement', 'Dots or built-up areas'], ['Transport', 'Roads, railways, bridges'], ['Mining', 'Mine symbol'], ['Services', 'School, church, hospital symbols']))]
    EX['t1'] = [('State two human features shown on a topographical map. (2 marks)', 'Roads and settlements.')]
    RV['t2'] = [Q('How do we enlarge or reduce part of a map?', OL('Draw a <b>grid</b> over the part of the map.', 'Draw a new grid with <b>bigger</b> (enlarge) or <b>smaller</b> (reduce) squares.', 'Copy the details square by square.', 'Add a title, key and new scale.'))]
    EX['t2'] = [('Which size of squares enlarges a map? (1 mark)', 'Bigger squares than the original.')]
    RV['t3'] = [Q('How do we draw a cross-section from a topographical map?', OL('Draw a <b>line</b> between two points.', 'Mark the <b>contours</b> on the edge of a strip of paper.', 'Draw a <b>base line</b> and vertical scale.', 'Plot the points and join them smoothly; label.'))]
    EX['t3'] = [('What is a cross-section? (2 marks)', 'A side view of the land along a line on the map.')]
    RV['t4'] = [Q('Why are topographical maps important?', UL('To <b>plan</b> roads, water supply and settlements.', 'To help <b>farmers</b> find land.', 'To help <b>tourists</b> find their way.', 'For <b>defence</b> and security.'), kiq=True)]
    EX['t4'] = [('Give two uses of topographical maps. (2 marks)', 'Planning roads and finding the way.')]
    return RV, EX

def quiz():
    T = [o[1] for o in OUT]; Q_ = {}
    Q_['t1'] = [mcq(T[0], 'Contour lines show:', 'Height of land', ['Rainfall', 'Population', 'Language']), mcq(T[0], 'The key explains:', 'The symbols', ['The history', 'The weather', 'The population']), mcq(T[0], 'A mine symbol shows:', 'Mining', ['Farming', 'Fishing', 'Tourism']), tf(T[0], 'Topographical maps show both natural and human features.', True)]
    Q_['t2'] = [mcq(T[1], 'To enlarge a map using a grid you use:', 'Bigger squares', ['Smaller squares', 'No squares', 'Circles']), mcq(T[1], 'To reduce a map you use:', 'Smaller squares', ['Bigger squares', 'Triangles', 'No grid']), tf(T[1], 'The scale must change when a map is enlarged.', True)]
    Q_['t3'] = [mcq(T[2], 'A cross-section is a:', 'Side view of the land', ['Top view only', 'Photo', 'Table']), mcq(T[2], 'We mark contours on:', 'The edge of a strip of paper', ['The sky', 'The sea', 'A ruler only']), tf(T[2], 'A cross-section should have a title and labels.', True)]
    Q_['t4'] = [mcq(T[3], 'Who uses topographical maps?', 'Planners, farmers and tourists', ['Nobody', 'Only pilots', 'Only teachers']), tf(T[3], 'Topographical maps help in planning.', True)]
    return Q_

def module():
    NT, PR, (RV, EX), QZ = notes(), practice(), revision(), quiz()
    import ssx
    O2, NT, PR, RV, EX, QZ = combine(OUT, NT, PR, RV, EX, QZ, ssx.exts(ID, len(OUT)))
    return assemble(ID, TITLE, KIQ, O2, GLOSS, NT, PR, RV, EX, QZ, [('A line joining places of the same height', 'contour line'), ('A side view of the land', 'cross-section'), ('Explains the symbols on a map', 'key'), ('Real distance compared with map distance', 'scale')], hero='baraka')
