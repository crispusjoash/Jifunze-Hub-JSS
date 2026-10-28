"""Grade 9 Agriculture and Nutrition 1.3 Integrated Farming (KICD design: 12 lessons)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from scimod import *

ID, TITLE = '1-3', 'Integrated Farming'
KIQ = ['How can integrated farming help to conserve resources?']
OUT = [('a', 'Describe the components of integrated farming in conserving resources'), ('b', 'Make a model of integrated farming for conservation of resources'), ('c', 'Appreciate the importance of integrated farming in conservation of resources')]
GLOSS = [('Integrated farming', 'Keeping several farm enterprises together on the same land so that the waste of one becomes the input of another.'), ('Enterprise', 'A single farming activity, such as rabbit keeping or growing vegetables.'), ('Aquaculture', 'Rearing fish in ponds.'), ('Manure', 'Droppings and other organic matter used to feed crops.'), ('Recycling', 'Using waste again instead of throwing it away.'),
         ('Model', 'A small copy or plan that shows how something is arranged.'), ('Resource', 'Anything useful, such as land, water, feed, manure and labour.')]

def farm(x=120, y=170):
    o = [BX(x, y, 760, 300, WH)]
    o += [OV(x + 150, y + 90, 90, 45, BL), W('fish pond', x + 150, y + 100, s=30, c=BL, k='center'), BX(x + 330, y + 35, 160, 90, OR), W('rabbits', x + 410, y + 90, s=30, c=OR, k='center'), BX(x + 540, y + 35, 160, 90, Y), W('poultry', x + 620, y + 90, s=30, c=Y, k='center'), BX(x + 200, y + 190, 360, 90, GR), W('vegetable garden', x + 380, y + 245, s=34, c=GR, k='center')]
    o += [AR((x + 330, y + 80), (x + 255, y + 195), PK), AR((x + 540, y + 105), (x + 450, y + 190), PK), AR((x + 225, y + 130), (x + 280, y + 190), BL), AR((x + 290, y + 220), (x + 360, y + 200), GR)]
    return o

def notes():
    a = board('Components of integrated farming', [
        B('Integrated farming means keeping several farm enterprises together on the same land, so that the waste from one becomes a useful input for another. Nothing is wasted, and the land, water and feed are used well.', head('What is integrated farming?'), steps(['several enterprises together', 'waste of one feeds another', 'nothing is wasted'], 160, 240, dy=95, s=50, colors=[BL, GR, OR]), clear=True),
        B('Common components are fish rearing in a pond, rabbit keeping, poultry keeping and growing vegetables. They can all be placed on the same plot, with the vegetable garden, the animal houses and the pond close to each other.', head('Four enterprises'), steps(['fish rearing: pond', 'rabbit keeping', 'poultry keeping', 'vegetable production'], 220, 225, dy=80, s=50, colors=[BL, OR, Y, GR]), clear=True),
        B('Here is how they link. Rabbit and poultry droppings make manure for the vegetables. Pond water, rich in nutrients, waters the garden. Vegetable leaves feed rabbits and fish. Poultry droppings feed the small plants in the pond that the fish eat.', head('How they link'), *farm(), clear=True),
        B('Integrated farming conserves resources. Waste is recycled, so less fertiliser, feed and water are bought. Land is used fully. The farmer gets food and income from many sources, and pollution is reduced.', head('Saves resources'), steps(['waste is recycled', 'less fertiliser and feed to buy', 'land and water used fully', 'less pollution'], 160, 225, dy=80, s=48, colors=[GR, Y, BL, OR]), clear=True),
    ])
    b = board('Making a model', [
        B('To make a model of an integrated farm, first visit a farm or search for information about integrated farming. Then sketch your plan on paper. Decide where each enterprise goes, and draw arrows to show how the waste moves.', head('Plan and sketch'), steps(['visit a farm or search online', 'sketch the layout', 'show each enterprise', 'draw arrows for the flow of waste'], 160, 225, dy=80, s=46, colors=[BL, GR, OR, Y]), clear=True),
        B('Collect waste materials, such as pieces of wood, cartons, cardboard and paper, to make the model, which is also a way of caring for the environment. Cut, shape and stick them onto a base, and colour and label each part.', head('Build the model'), steps(['collect waste cartons, wood, paper', 'cut, shape and stick on a base', 'colour and label each part', 'show the arrows of waste flow'], 160, 225, dy=80, s=46, colors=[GR, BL, OR, Y]), clear=True),
        B('Present your model to the class. Explain each enterprise, how the waste moves, and the benefits of the integration. Listen to others and respect their creative work, and say what you like in each model.', head('Present it'), steps(['explain each enterprise', 'show how the waste moves', 'explain the benefits', 'respect others\' models'], 160, 225, dy=80, s=46, colors=[BL, GR, OR, Y]), clear=True),
    ])
    c = board('Importance of integrated farming', [
        B('Integrated farming helps us to conserve our resources, protect the environment, and earn a steady income and food. It is good for small farms, because even a small plot can keep fish, rabbits, hens and vegetables together.', head('Why it is important'), steps(['conserves resources', 'protects the environment', 'income and food from many sources', 'fits small farms'], 160, 225, dy=80, s=46, colors=[GR, BL, Y, OR]), clear=True),
        B('Be creative and responsible. Think of how you could improve a farm with waste you have, be careful with animals and water, and respect others who work the land. Farming gives us food and jobs.', head('Be creative'), steps(['think of new links', 'care for animals and water', 'respect farmers', 'farming gives food and jobs'], 160, 225, dy=80, s=46, colors=[BL, GR, OR, Y]), clear=True),
    ])
    return {'t1': [a], 't2': [b], 't3': [c]}

def practice():
    return {'t1': [MATCH('Match each enterprise to what it gives to another', [('Rabbits and poultry', 'Droppings as manure for vegetables'), ('Fish pond', 'Nutrient-rich water for the garden'), ('Vegetable garden', 'Leaves to feed rabbits and fish'), ('Poultry droppings', 'Food for plants in the fish pond')]),
                   SORT('Is it a component of integrated farming?', [('y', 'Component'), ('n', 'Not a component')], [('Fish rearing', 'y'), ('Rabbit keeping', 'y'), ('Poultry keeping', 'y'), ('Vegetable production', 'y'), ('Burning crop waste', 'n')])],
            't2': [ORDER('Put the steps of making a model in order', ['Visit a farm or search for information', 'Sketch the layout of the enterprises', 'Collect waste cartons, wood and paper', 'Build, colour and label the model', 'Present it to the class']),
                   ACT('Model of an integrated farm', 'Make a model that shows how enterprises are linked.', ['Sketch fish, rabbits, poultry and vegetables on one plot.', 'Build the model from waste cartons, cardboard and paper.', 'Add arrows to show how waste is reused.', 'Present your model and explain the benefits.'], 'Use scissors carefully and keep glue away from your face.')],
            't3': [SCEN('A small farm', 'A family has only a small plot. How can integrated farming help them?', ('They can keep a few rabbits, hens and fish and grow vegetables, using each one\'s waste', 'Correct! Integration makes good use of a small plot.'), [('Integrated farming is only for large farms', 'Small plots can use it too.'), ('They should grow nothing', 'Integration gives food and income even from a small plot.')])]}

def revision():
    RV, EX = {}, {}
    RV['t1'] = [Q('What are the components of integrated farming, and how do they conserve resources?', DIA('hub', 'Integrated farming: the waste of one enterprise feeds another', centre='Integrated farm', items=['Fish pond', 'Rabbits', 'Poultry', 'Vegetables']), UL('<b>Rabbit and poultry droppings</b> become manure for vegetables.', '<b>Pond water</b> irrigates the garden; vegetable leaves feed rabbits and fish.', 'Waste is <b>recycled</b>, so less feed, fertiliser and water are bought.'), kiq=True)]
    EX['t1'] = [('Name three components of integrated farming. (3 marks)', 'Fish rearing, rabbit keeping, poultry keeping, vegetable production (any three).')]
    RV['t2'] = [Q('How do we make a model of integrated farming?', OL('Search or visit to learn about integrated farming.', 'Sketch the layout and show how the waste flows.', 'Build from waste materials such as <b>cartons, cardboard and paper</b>.', 'Colour, label and <b>present</b> the model.'))]
    EX['t2'] = [('State two materials you could use to make a model of an integrated farm. (2 marks)', 'Cartons and cardboard.')]
    RV['t3'] = [Q('Why is integrated farming important in conserving resources?', UL('It <b>recycles waste</b> and saves feed, fertiliser and water.', 'It uses the <b>land fully</b> and suits small farms.', 'It gives <b>food and income</b> from many sources and reduces pollution.'))]
    EX['t3'] = [('Give two benefits of integrated farming. (2 marks)', 'Recycling of waste; income from many sources.')]
    return RV, EX

def quiz():
    T = [o[1] for o in OUT]; Q_ = {}
    Q_['t1'] = [mcq(T[0], 'In integrated farming the waste of one enterprise:', 'Feeds another', ['Is burnt', 'Is thrown into rivers', 'Is wasted']), mcq(T[0], 'Which is a component?', 'Fish rearing', ['Mining', 'Logging', 'Fishing with nets only']), mcq(T[0], 'Rabbit droppings make:', 'Manure', ['Fish', 'Plastic', 'Water']), tf(T[0], 'Integrated farming recycles waste.', True)]
    Q_['t2'] = [mcq(T[1], 'A model of a farm can be made from:', 'Waste cartons and paper', ['Gold', 'Live animals', 'Glass only']), mcq(T[1], 'In the model, arrows show:', 'How waste moves between enterprises', ['The weather', 'The price', 'Nothing']), tf(T[1], 'We should respect others\' creative work.', True)]
    Q_['t3'] = [mcq(T[2], 'Integrated farming conserves:', 'Resources', ['Only money', 'Nothing', 'Only time']), tf(T[2], 'Integrated farming can be done on a small plot.', True)]
    return Q_

def module():
    NT, PR, (RV, EX), QZ = notes(), practice(), revision(), quiz()
    import agrix
    O2, NT, PR, RV, EX, QZ = combine(OUT, NT, PR, RV, EX, QZ, agrix.exts(ID, len(OUT)))
    return assemble(ID, TITLE, KIQ, O2, GLOSS, NT, PR, RV, EX, QZ, [('Several enterprises on one plot', 'integrated farming'), ('Rearing fish in ponds', 'aquaculture'), ('Droppings used to feed crops', 'manure'), ('Using waste again', 'recycling')], hero='amani')
