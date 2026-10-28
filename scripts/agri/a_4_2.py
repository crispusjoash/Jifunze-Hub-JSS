"""Grade 9 Agriculture and Nutrition 4.2 Homemade Sun Dryer (KICD design: 13 lessons)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from scimod import *

ID, TITLE = '4-2', 'Homemade Sun Dryer'
KIQ = ['How can innovative technology be used to preserve vegetables?']
OUT = [('a', 'Describe how to make a homemade sun dryer for vegetables'), ('b', 'Construct a homemade sun dryer to preserve vegetables'), ('c', 'Adopt the use of a homemade sun dryer in the preservation of vegetables')]
GLOSS = [('Sun dryer', 'A closed box that uses the heat of the Sun to dry food faster and more cleanly than open-air drying.'), ('Preservation', 'Treating food so that it keeps for a long time without spoiling.'), ('Drying tray', 'A flat frame with a mesh base on which food is spread to dry.'), ('Transparent cover', 'A clear sheet of plastic or glass that lets in sunlight and traps heat.'), ('Ventilation', 'Openings that let moist air out and fresh air in.'),
         ('Blanching', 'Dipping vegetables in boiling water for a short time before drying to keep colour and kill germs.'), ('Post-harvest loss', 'Food lost after harvest because of spoilage.'), ('Insulation', 'Material that keeps heat from escaping.')]

def dryer(x=130, y=190):
    o = [PG([(x, y + 150), (x + 500, y + 150), (x + 500, y + 250), (x, y + 250)], WH, fill='#8c6a3f'), PG([(x, y + 150), (x + 500, y + 150), (x + 500, y + 110), (x, y + 70)], BL, fill='#d6ecfb'), LN((x, y + 70), (x + 500, y + 110), BL, width=5)]
    o += [LN((x + 40, y + 190), (x + 460, y + 190), GY, width=4), LN((x + 40, y + 220), (x + 460, y + 220), GY, width=4), LN((x + 20, y + 250), (x + 20, y + 290), WH, width=6), LN((x + 480, y + 250), (x + 480, y + 290), WH, width=6)]
    o += [CI(x + 40, y + 20, 30, Y, fill='#f7b500'), AR((x + 80, y + 40), (x + 180, y + 90), Y), W('sunlight', x + 120, y, s=30, c=Y), W('clear cover', x + 380, y + 50, s=30, c=BL), W('trays with mesh', x + 250, y + 270, s=30, c=GR), W('air vents', x + 520, y + 200, s=28, c=OR)]
    return o

def notes():
    a = board('How a sun dryer works', [
        B('Vegetables spoil quickly after harvest because they contain a lot of water. Drying removes the water, so they can be kept for months. A sun dryer is a box that uses the Sun\'s heat to dry food faster and more cleanly than leaving it in the open.', head('Why dry vegetables?'), steps(['vegetables spoil quickly', 'drying removes the water', 'food keeps for months', 'less post-harvest loss'], 160, 225, dy=80, s=46, colors=[RD, BL, GR, Y]), clear=True),
        B('A sun dryer is a box facing the Sun, with a transparent cover that lets sunlight in and traps heat. Inside is a dark base that absorbs heat, and trays with mesh bottoms hold the vegetables. Vents let moist air out and keep insects out.', head('Parts of a sun dryer'), *dryer(), clear=True),
        B('Sunlight passes through the clear cover and heats the black base and air inside. The warm air takes water from the vegetables and rises out through the upper vents, while fresh air enters below. The vegetables dry in a few days.', head('Heat and air flow'), steps(['sunlight warms the black base', 'warm air takes up water', 'moist air leaves by the vents', 'fresh air enters below'], 160, 225, dy=80, s=46, colors=[Y, OR, BL, GR]), clear=True),
    ])
    b = board('Constructing the dryer', [
        B('Use local materials. For the frame, use wooden planks or a strong box. Use clear polythene or glass for the cover, black paint or paper for the base, wire mesh or a net for the trays, and nails and wood glue to join the parts.', head('Materials'), steps(['wooden frame or strong box', 'clear polythene or glass cover', 'black base for heat', 'mesh for trays; nails'], 160, 225, dy=80, s=46, colors=[OR, BL, GY, GR]), clear=True),
        B('First sketch a design with sizes. Cut and join the wooden frame, and make it slope so the cover faces the Sun. Paint the inside black. Fix the trays on supports, and cut vents near the bottom and the top, covered with net against insects.', head('Build it'), steps(['sketch the design with sizes', 'cut and join the frame; slope it', 'paint inside black', 'trays on supports; vents with net'], 160, 225, dy=80, s=44, colors=[BL, GR, GY, OR]), clear=True),
        B('Fix the transparent cover on top with nails or a strip of wood so that it fits tightly but can be opened. Raise the dryer on legs, off the ground, and place it in full sun, turned to face the Sun. Test it before use.', head('Fix the cover'), steps(['fit the cover tightly', 'make it easy to open', 'raise the dryer on legs', 'place in full sun and test it'], 160, 225, dy=80, s=46, colors=[BL, GR, OR, Y]), clear=True),
        B('Be safe with tools. Wear safety goggles when sawing, hammer carefully, and keep fingers clear. Ask for help when you need it. Work as a team and share the jobs, as everyone can use their skills to help solve the problem of vegetable spoilage.', head('Safety and teamwork'), steps(['goggles when sawing', 'hammer carefully', 'share the jobs', 'solve a community problem'], 160, 225, dy=80, s=46, colors=[RD, OR, GR, BL]), clear=True),
    ])
    c = board('Using the dryer', [
        B('Prepare the vegetables. Wash them with clean water, remove bad parts, and slice them thinly and evenly. Blanching in boiling water for a minute or two keeps the colour and kills germs. Drain them well.', head('Prepare the vegetables'), steps(['wash with clean water', 'remove bad parts, slice thinly', 'blanch for a minute or two', 'drain well'], 160, 225, dy=80, s=46, colors=[BL, GR, OR, Y]), clear=True),
        B('Spread the slices in a single layer on the trays, not touching. Place the trays in the dryer, close it, and turn it to face the Sun. Dry for two to three days, moving the trays around if needed, until the vegetables are crisp and brittle.', head('Dry them'), steps(['spread in a single layer', 'close the dryer; face the Sun', 'dry for 2 to 3 days', 'ready when crisp and brittle'], 160, 225, dy=80, s=46, colors=[GR, Y, OR, BL]), clear=True),
        B('Let the dried vegetables cool, then pack them in clean, dry, airtight containers or bags and label them with the date. Store in a cool, dry place. To use them, soak in water first and cook. Dried vegetables keep for many months.', head('Store them'), steps(['cool, then pack in airtight containers', 'label with the date', 'store cool and dry', 'soak in water before cooking'], 160, 225, dy=80, s=46, colors=[BL, Y, GR, OR]), clear=True),
        B('Adopt the sun dryer. It saves vegetables that would spoil, so there is food in the dry season, and it adds nutrition to meals. Farmers can sell dried vegetables for income. Sharing the idea helps the community fight food spoilage.', head('Why adopt it?'), steps(['saves vegetables from spoiling', 'food and nutrition all year', 'income from selling dried vegetables', 'share the idea'], 160, 225, dy=80, s=46, colors=[GR, BL, Y, OR]), clear=True),
    ])
    return {'t1': [a], 't2': [b], 't3': [c]}

def practice():
    return {'t1': [MATCH('Match each part of the sun dryer to its job', [('Transparent cover', 'Lets sunlight in and traps heat'), ('Black base', 'Absorbs heat'), ('Mesh trays', 'Hold the vegetables'), ('Vents', 'Let moist air out and fresh air in')]),
                   SORT('Is it a good or poor feature of a sun dryer?', [('g', 'Good'), ('p', 'Poor')], [('Clear cover facing the Sun', 'g'), ('Net over the vents', 'g'), ('Raised off the ground', 'g'), ('Placed in deep shade', 'p'), ('No vents at all', 'p')])],
            't2': [ORDER('Put the steps of building a sun dryer in order', ['Sketch the design with sizes', 'Cut and join the frame', 'Paint the inside black', 'Fix trays and vents with net', 'Fit the transparent cover']),
                   ACT('Build a sun dryer', 'Design and build a homemade sun dryer.', ['Sketch the dryer and list the local materials you need.', 'Build the frame, paint it black and fix the trays.', 'Add vents with net and fit the clear cover.', 'Test it in the sun and note the temperature.'], 'Wear goggles when sawing, hammer carefully and share the jobs safely.')],
            't3': [ORDER('Put the steps of drying vegetables in order', ['Wash and slice the vegetables', 'Blanch them and drain', 'Spread in a single layer on the trays', 'Dry in the sun for two to three days', 'Pack in airtight containers and label']),
                   ACT('Dry vegetables', 'Use your dryer to dry vegetables.', ['Wash, slice and blanch the vegetables.', 'Spread them on the trays and place the dryer in the sun.', 'Check each day and record how they change.', 'Store the dried vegetables and write how you would use them.'], 'Wash your hands and use clean tools when handling food.')]}

def revision():
    RV, EX = {}, {}
    RV['t1'] = [Q('How can innovative technology be used to preserve vegetables, and how does a sun dryer work?', UL('A <b>sun dryer</b> uses the heat of the Sun to <b>remove water</b> from vegetables so they keep.'), TB(['Part', 'Job'], ['Transparent cover', 'Lets in sunlight, traps heat'], ['Black base', 'Absorbs heat'], ['Mesh trays', 'Hold the vegetables'], ['Vents with net', 'Let moist air out; keep insects out']), kiq=True)]
    EX['t1'] = [('Name three parts of a sun dryer and state their functions. (3 marks)', 'Clear cover traps heat; mesh trays hold the vegetables; vents let moist air out.')]
    RV['t2'] = [Q('How do we construct a homemade sun dryer?', OL('<b>Sketch</b> the design and gather local materials.', 'Build the <b>frame</b> and paint the inside black.', 'Fix <b>trays</b> and <b>vents with net</b>.', 'Fit the <b>transparent cover</b>.', 'Place it in full sun and test it.'), P('Use tools safely: <b>goggles</b> for sawing, careful hammering, share the jobs.'))]
    EX['t2'] = [('List four materials for making a sun dryer. (4 marks)', 'Wood, clear polythene, black paint, wire mesh.')]
    RV['t3'] = [Q('How do we use a sun dryer to preserve vegetables?', OL('Wash, remove bad parts, slice thinly and <b>blanch</b>.', 'Spread in a <b>single layer</b> on trays.', 'Dry for 2 to 3 days until <b>crisp</b>.', 'Cool, pack in <b>airtight containers</b> and label.'), UL('It prevents <b>spoilage</b>, gives food in the dry season and can bring <b>income</b>.'))]
    EX['t3'] = [('Describe how to dry kale in a sun dryer. (4 marks)', 'Wash, slice, blanch, spread on trays, dry two to three days, then pack.')]
    return RV, EX

def quiz():
    T = [o[1] for o in OUT]; Q_ = {}
    Q_['t1'] = [mcq(T[0], 'A sun dryer uses:', 'Heat from the Sun', ['Electricity only', 'Cold air', 'Rain']), mcq(T[0], 'The cover of a sun dryer should be:', 'Transparent', ['Black', 'Metal', 'Wood']), mcq(T[0], 'The base is painted black to:', 'Absorb heat', ['Reflect heat', 'Cool the food', 'Cut costs only']), tf(T[0], 'Vents let moist air escape.', True)]
    Q_['t2'] = [mcq(T[1], 'The dryer should be:', 'Raised off the ground', ['Buried', 'Placed in the shade', 'Left open']), mcq(T[1], 'Trays should have a base made of:', 'Mesh', ['Solid metal', 'Rock', 'Wet paper']), mcq(T[1], 'When sawing wood we wear:', 'Safety goggles', ['Sunglasses only', 'Nothing', 'Perfume']), tf(T[1], 'Vents should be covered with net to keep insects out.', True)]
    Q_['t3'] = [mcq(T[2], 'Vegetables are dried until they are:', 'Crisp and brittle', ['Soaking wet', 'Soft', 'Hot']), mcq(T[2], 'Dried vegetables are stored in:', 'Airtight containers', ['Open baskets in the sun', 'Rivers', 'Buckets of water']), mcq(T[2], 'Blanching:', 'Keeps colour and kills germs', ['Ruins taste', 'Adds water', 'Causes rust']), tf(T[2], 'Dried vegetables can be eaten in the dry season.', True)]
    return Q_

def module():
    NT, PR, (RV, EX), QZ = notes(), practice(), revision(), quiz()
    import agrix
    O2, NT, PR, RV, EX, QZ = combine(OUT, NT, PR, RV, EX, QZ, agrix.exts(ID, len(OUT)))
    return assemble(ID, TITLE, KIQ, O2, GLOSS, NT, PR, RV, EX, QZ, [('A box that uses the Sun to dry food', 'sun dryer'), ('Making food keep a long time', 'preservation'), ('A flat frame with a mesh base', 'tray'), ('A short dip in boiling water before drying', 'blanching')], hero='baraka')
