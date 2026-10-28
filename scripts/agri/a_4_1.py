"""Grade 9 Agriculture and Nutrition 4.1 Grafting in Plants (KICD design: 13 lessons)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from scimod import *

ID, TITLE = '4-1', 'Grafting in Plants'
KIQ = ['Why is grafting done on a plant?']
OUT = [('a', 'Describe grafting as a method of plant propagation'), ('b', 'Carry out grafting for various purposes'), ('c', 'Take care of the grafted plant to ensure a successful union'), ('d', 'Appraise grafting for aesthetic, repair, improvement and rejuvenation purposes')]
GLOSS = [('Grafting', 'Joining a piece of one plant, the scion, onto the rooted part of another, the rootstock, so that they grow as one plant.'), ('Scion', 'The shoot or bud cut from the plant we want to multiply.'), ('Rootstock', 'The rooted plant onto which the scion is joined.'), ('Cambium', 'The thin growing layer under the bark that must touch in both parts for the graft to take.'), ('Union', 'The point where the scion and the rootstock join and grow together.'),
         ('Grafting tape', 'A stretchy tape that holds the scion and rootstock tightly together.'), ('Propagation', 'Making new plants from existing ones.'), ('Rejuvenation', 'Making an old or poor plant grow strongly again.'), ('Compatible', 'Closely related enough to join and grow together, such as mango on mango.')]

def graft(x=300, y=200, c=GR):
    o = [LN((x, y + 250), (x, y + 110), OR, width=14), PG([(x - 18, y + 112), (x, y + 70), (x + 18, y + 112)], OR, fill='#8c6a3f'), LN((x, y + 70), (x + 60, y - 20), c, width=8), LN((x + 60, y - 20), (x + 90, y - 80), c, width=6), CI(x + 110, y - 100, 28, c, fill='#2eab4f'), PG([(x - 24, y + 92), (x + 24, y + 92), (x + 24, y + 124), (x - 24, y + 124)], WH, fill='#f7e68f')]
    return o + [W('scion', x + 160, y - 20, s=32, c=GR), W('graft union', x + 130, y + 110, s=32, c=Y), W('rootstock', x + 130, y + 210, s=32, c=OR)]

def notes():
    a = board('What is grafting?', [
        B('Grafting is joining a piece of one plant, called the scion, onto the rooted part of another plant, called the rootstock, so that they grow together as one plant. It is a way of propagating plants, which means making new plants.', head('Grafting'), *graft(), clear=True),
        B('The scion gives the shoots, leaves, flowers and fruit. The rootstock gives the strong roots and the stem. The two must be closely related, or compatible, such as mango on mango or citrus on citrus, so that they can join and grow.', head('Scion and rootstock'), steps(['scion: shoots, flowers, fruit', 'rootstock: roots and stem', 'must be compatible: mango on mango', 'joined at the graft union'], 160, 225, dy=80, s=46, colors=[GR, OR, BL, Y]), clear=True),
        B('Plants are grafted for several purposes. Repair: to mend a damaged plant. Aesthetic: beauty, like roses of many colours on one plant. Rejuvenation: making old trees grow strongly again. Improvement: better fruit or disease resistance.', head('Why graft?'), steps(['repair a damaged plant', 'aesthetic: beauty', 'rejuvenate old plants', 'improvement: better fruit, disease resistance'], 160, 225, dy=80, s=44, colors=[RD, PK, GR, Y]), clear=True),
    ])
    b = board('Carrying out a graft', [
        B('Get ready. Collect a sharp, clean knife or secateurs, grafting tape, a healthy rootstock and healthy scion wood from a good parent plant. Wash the knife and your hands. A resource person, such as an extension officer, can guide you.', head('Get ready'), steps(['sharp, clean knife', 'grafting tape', 'healthy rootstock and scion', 'guidance from a resource person'], 160, 225, dy=80, s=46, colors=[RD, BL, GR, OR]), clear=True),
        B('Cleft graft. Cut the rootstock straight across and split it about three centimetres. Cut the bottom of the scion into a wedge. Push the wedge into the split so that the green layers under the bark, the cambium, line up on one side.', head('Cleft grafting'), steps(['cut the rootstock; split it', 'cut the scion into a wedge', 'insert so the cambium lines up', 'cambium contact = successful union'], 160, 225, dy=80, s=44, colors=[OR, GR, BL, Y]), clear=True),
        B('Wrap the joint tightly with grafting tape so that the scion cannot move and no air or water gets in. Seal the cut top of the scion, and label the graft. Be very careful with the knife, and cut away from your body.', head('Bind and label'), steps(['wrap tightly with grafting tape', 'seal cut surfaces', 'label with the date and type', 'cut away from your body'], 160, 225, dy=80, s=46, colors=[BL, GR, Y, RD]), clear=True),
    ])
    c = board('Caring for the grafted plant', [
        B('Care helps the union take. Water the plant regularly and keep it in a shady, sheltered place at first. Protect the union from rain, wind, animals and ants. Do not knock or move the scion until the graft has healed.', head('Protect the union'), steps(['water regularly', 'shade and shelter at first', 'protect from rain, wind, animals', 'do not move the scion'], 160, 225, dy=80, s=46, colors=[BL, GR, OR, RD]), clear=True),
        B('After a few weeks, when new leaves show, the union has taken. Remove the grafting tape so it does not strangle the stem. Remove any shoots and buds that grow on the rootstock below the graft, as these take food from the scion.', head('After the union takes'), steps(['new leaves: the union has taken', 'remove the grafting tape', 'remove buds and shoots on the rootstock', 'keep weeding and watering'], 160, 225, dy=80, s=44, colors=[GR, BL, OR, Y]), clear=True),
    ])
    d = board('Appraising grafting', [
        B('Grafting has many advantages. Grafted plants fruit earlier, give better and uniform fruit, and can resist pests and diseases and bad soils. A damaged plant can be repaired, and an old plant made young again, instead of being cut down.', head('Benefits'), steps(['earlier fruiting', 'better, uniform fruit', 'resists pests, diseases, poor soil', 'repairs and rejuvenates plants'], 160, 225, dy=80, s=46, colors=[GR, Y, BL, OR]), clear=True),
        B('Grafting also has limits. It needs skill and clean tools, only compatible plants can be joined, and a failed graft wastes time. But with practice it is a cheap way to improve and multiply good plants, and grafted seedlings can be sold.', head('Limits and value'), steps(['needs skill and clean tools', 'only compatible plants', 'practice improves success', 'income from grafted seedlings'], 160, 225, dy=80, s=46, colors=[RD, OR, GR, Y]), clear=True),
    ])
    return {'t1': [a], 't2': [b], 't3': [c], 't4': [d]}

def practice():
    return {'t1': [MATCH('Match each term to its meaning', [('Scion', 'The piece joined onto the rootstock'), ('Rootstock', 'The rooted plant that receives the scion'), ('Cambium', 'The growing layer under the bark'), ('Graft union', 'Where scion and rootstock join'), ('Propagation', 'Making new plants')]),
                   SORT('Which purpose of grafting is it?', [('r', 'Repair'), ('a', 'Aesthetic'), ('j', 'Rejuvenation'), ('i', 'Improvement')], [('Mending a damaged tree trunk', 'r'), ('Roses of many colours on one plant', 'a'), ('Making an old mango tree fruit well again', 'j'), ('Getting a better, disease-resistant variety', 'i')])],
            't2': [ORDER('Put the steps of cleft grafting in order', ['Cut the rootstock across and split it', 'Cut the scion into a wedge', 'Insert the scion so the cambium lines up', 'Wrap tightly with grafting tape', 'Label the graft']),
                   ACT('Graft a plant', 'Carry out a graft with the help of a resource person.', ['Prepare a sharp, clean knife, tape, a rootstock and scion wood.', 'Make the cuts and join the scion to the rootstock.', 'Bind with grafting tape and label it.', 'Place it in a shady place and record what you did.'], 'Cut away from your body and let the resource person supervise the knife work.')],
            't3': [ORDER('Put the care of a grafted plant in order', ['Place it in shade and water it', 'Protect the union from rain and animals', 'Wait until new leaves show', 'Remove the grafting tape', 'Remove shoots from the rootstock']),
                   SCEN('Rootstock shoots', 'A new shoot is growing from the rootstock below the graft. What should you do?', ('Remove it, because it takes food from the scion', 'Correct! Rootstock shoots weaken the graft.'), [('Let it grow', 'It will compete with the scion.'), ('Cut the scion', 'The scion is the part you want.')])],
            't4': [SCEN('An old tree', 'A farmer has an old avocado tree that gives little fruit. How can grafting help?', ('Graft a good variety onto it to rejuvenate and improve it', 'Correct! Grafting can rejuvenate and improve old trees.'), [('Cut down the tree always', 'Grafting can renew it.'), ('Do nothing', 'The tree will keep giving little fruit.')])]}

def revision():
    RV, EX = {}, {}
    RV['t1'] = [Q('Why is grafting done on a plant?', P('<b>Grafting</b> joins a <b>scion</b> (shoot) to a <b>rootstock</b> (rooted plant) so that they grow as one.'), TB(['Purpose', 'Meaning'], ['Repair', 'Mend a damaged plant'], ['Aesthetic', 'Beauty, e.g. roses of many colours'], ['Rejuvenation', 'Make an old plant grow strongly again'], ['Improvement', 'Better fruit, disease resistance, earlier fruiting']), kiq=True)]
    EX['t1'] = [('Define grafting and name its two parts. (3 marks)', 'Joining a scion to a rootstock so they grow as one; scion and rootstock.')]
    RV['t2'] = [Q('How do we carry out cleft grafting?', OL('Gather a <b>clean, sharp knife</b>, tape, rootstock and scion.', 'Split the rootstock; cut the scion into a <b>wedge</b>.', 'Insert so the <b>cambium lines up</b>.', 'Wrap with <b>grafting tape</b> and label.'), P('Cut away from your body and get guidance from a resource person.'))]
    EX['t2'] = [('Why must the cambium of the scion and rootstock touch? (2 marks)', 'So the cells can grow together and form a union.')]
    RV['t3'] = [Q('How do we take care of a grafted plant?', UL('Water it and keep it in <b>shade</b> and shelter.', 'Protect the <b>union</b>; do not knock the scion.', 'When new leaves show, <b>remove the tape</b>.', 'Remove <b>buds and shoots on the rootstock</b>.'))]
    EX['t3'] = [('State two ways of caring for a grafted plant. (2 marks)', 'Water it and keep it in shade; remove shoots from the rootstock.')]
    RV['t4'] = [Q('How do we appraise grafting for its different purposes?', UL('<b>Benefits:</b> earlier fruiting, better fruit, resistance to disease, repair and rejuvenation.', '<b>Limits:</b> needs skill and clean tools; only compatible plants can be joined.', 'It can bring <b>income</b> from grafted seedlings.'))]
    EX['t4'] = [('Give two advantages of grafting. (2 marks)', 'Earlier and better fruit; it can repair or rejuvenate plants.')]
    return RV, EX

def quiz():
    T = [o[1] for o in OUT]; Q_ = {}
    Q_['t1'] = [mcq(T[0], 'The scion is the:', 'Piece joined to the rootstock', ['Root of the plant', 'Soil', 'Fruit']), mcq(T[0], 'The rootstock provides:', 'Roots and stem', ['Flowers only', 'Fruit only', 'Leaves only']), mcq(T[0], 'Grafting is a method of:', 'Propagation', ['Harvesting', 'Pruning only', 'Weeding']), tf(T[0], 'Only compatible plants can be grafted together.', True)]
    Q_['t2'] = [mcq(T[1], 'In a graft the cambium layers must:', 'Touch each other', ['Be far apart', 'Be removed', 'Be painted']), mcq(T[1], 'A graft is held together with:', 'Grafting tape', ['Glue only', 'String of wool', 'Nothing']), mcq(T[1], 'When using the knife we cut:', 'Away from the body', ['Towards the body', 'Anywhere', 'Without looking']), tf(T[1], 'A resource person can guide grafting.', True)]
    Q_['t3'] = [mcq(T[2], 'After the union takes we remove:', 'The grafting tape', ['The scion', 'The roots', 'The soil']), mcq(T[2], 'Shoots on the rootstock should be:', 'Removed', ['Encouraged', 'Painted', 'Watered more']), tf(T[2], 'A grafted plant should be protected from knocks.', True)]
    Q_['t4'] = [mcq(T[3], 'Grafting can make fruit trees:', 'Fruit earlier', ['Never fruit', 'Smaller', 'Die']), tf(T[3], 'Grafting can rejuvenate an old tree.', True)]
    return Q_

def module():
    NT, PR, (RV, EX), QZ = notes(), practice(), revision(), quiz()
    import agrix
    O2, NT, PR, RV, EX, QZ = combine(OUT, NT, PR, RV, EX, QZ, agrix.exts(ID, len(OUT)))
    return assemble(ID, TITLE, KIQ, O2, GLOSS, NT, PR, RV, EX, QZ, [('Joining a scion to a rootstock', 'grafting'), ('The shoot cut from the plant we want to multiply', 'scion'), ('The rooted plant that receives the scion', 'rootstock'), ('The growing layer under the bark', 'cambium')], hero='amani')
