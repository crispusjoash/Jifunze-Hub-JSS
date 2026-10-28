"""Grade 9 Creative Arts and Sports 2.10 Indigenous Kenyan Crafts (KICD design: 10 lessons): coil pottery and 2/1 twill weaving."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from artmod import *

ID, TITLE = '2-10', 'Indigenous Kenyan Crafts'
KIQ = ['Why is clay the preferred material for pottery?', 'How is a fabric woven?']
OUT = [('a', 'Describe the coil technique in pottery'), ('b', 'Model a vessel using the coil method'), ('c', 'Make a frame loom for weaving'), ('d', 'Make a fabric using the 2/1 twill weaving technique'), ('e', 'Display and critique own and others woven articles')]
GLOSS = [('Clay', 'A fine, sticky earth that can be shaped when wet and becomes hard when fired.'), ('Coil', 'A long rope of clay rolled by hand and used to build up a pot.'), ('Wedging', 'Pressing and folding clay to remove air bubbles and make it even.'), ('Incising', 'Decorating by cutting lines or patterns into the clay with a pointed tool.'), ('Firing', 'Heating dry pottery in a fire or kiln so that it turns hard and strong.'),
         ('Loom', 'A frame that holds threads tight for weaving.'), ('Warp', 'The threads that run up and down on a loom.'), ('Weft', 'The thread that goes across, over and under the warp threads.'), ('Twill', 'A weave with diagonal lines. In a 2/1 twill the weft goes over two warp threads and under one.'), ('Mitre joint', 'A joint made by cutting the ends of two pieces at 45 degrees so they form a right angle.')]

def pot(cx=300, base=450, n=7, c=OR):
    o = []
    widths = [60, 75, 90, 100, 95, 80, 62]
    for i in range(n):
        y = base - i * 34; w = widths[i]
        o += [OV(cx, y, w, 12, c)]
    o += [LN((cx - 60, base), (cx - 100, base - 3 * 34), c, width=4, ctrl=(cx - 95, base - 34)), LN((cx + 60, base), (cx + 100, base - 3 * 34), c, width=4, ctrl=(cx + 95, base - 34)), LN((cx - 100, base - 3 * 34), (cx - 62, base - 6 * 34), c, width=4), LN((cx + 100, base - 3 * 34), (cx + 62, base - 6 * 34), c, width=4)]
    return o

def loom(x=120, y=160, w=460, h=300, warps=9, weft_rows=0):
    o = [BX(x, y, w, h, '#c9a86b')]
    for i in range(warps):
        px = x + 30 + i * (w - 60) / (warps - 1); o += [CI(px, y + 16, 6, WH, fill=WH), CI(px, y + h - 16, 6, WH, fill=WH), LN((px, y + 16), (px, y + h - 16), BL, width=3)]
    return o

def twill(x=700, y=190, rows=6, cols=9, s=44):
    o = []
    for r in range(rows):
        for c in range(cols):
            top = (c + r) % 3 != 0                    # weft visible over two warp threads, hidden under one
            o.append(PG([(x + c * s, y + r * s), (x + (c + 1) * s, y + r * s), (x + (c + 1) * s, y + (r + 1) * s), (x + c * s, y + (r + 1) * s)], WH, fill='#e8761e' if top else '#2a8fe0'))
    return o

def notes():
    a = board('Coil pottery', [
        B('Pottery is making pots and vessels from clay. Clay is the preferred material because it is fine and sticky, easy to shape when wet, found in many places, cheap, and it turns hard and waterproof when fired.', head('Why clay?'), steps(['easy to shape when wet', 'found in many places, cheap', 'hard and strong when fired', 'holds water and food'], 200, 225, dy=80, s=48, colors=[BL, GR, OR, Y]), clear=True),
        B('The coil technique builds a pot from long ropes of clay called coils. First prepare the clay: remove stones and roots, dry and crush it, add water, then knead and wedge it to remove air bubbles that could make the pot burst when fired.', head('Prepare the clay'), steps(['source clay, remove impurities', 'dry, crush, add water', 'knead and wedge: no air bubbles'], 200, 240, dy=95, s=50, colors=[BL, GR, OR]), clear=True),
        B('Roll the clay between your palms and a flat surface to make coils of the same thickness. Coil on top of coil, from a flat base, to build up the walls. Each coil should lie on the one below it.', head('Make the coils'), *pot(300, 450), steps(['roll coils: same thickness', 'start with a flat base', 'coil on coil up the sides'], 800, 250, dy=80, s=38, colors=[BL, GR, OR]), clear=True),
    ])
    b = board('Modelling a vessel', [
        B('Join the coils firmly. Scratch the top of the lower coil, wet it with a little water, and press the new coil onto it. Smooth the joins with your thumb on the inside and outside so that the pot is strong and watertight.', head('Join the coils'), steps(['scratch the surfaces', 'wet them a little', 'press the coil firmly on', 'smoothen inside and outside'], 200, 225, dy=80, s=48, colors=[BL, GR, OR, Y]), clear=True),
        B('Shape the vessel as you build: make it wider for the belly and narrower for the neck. Smoothen the surface with a damp cloth or a smooth stone. Leave it in the shade until it is leather hard, which means dry enough to hold but not yet hard.', head('Shape and smooth'), *pot(300, 450), steps(['wider belly, narrower neck', 'smooth with a damp cloth', 'dry in shade: leather hard'], 800, 250, dy=80, s=36, colors=[BL, GR, OR]), clear=True),
        B('Decorate the slightly dry vessel by incising: cut lines, zigzags and dots into the clay with a pointed tool. Then let it dry completely in the shade, slowly, so that it does not crack. Never put a damp pot in the fire.', head('Decorate and dry'), steps(['incise patterns with a pointed tool', 'dry completely in the shade', 'slow drying, no cracks', 'never fire a damp pot'], 200, 225, dy=80, s=46, colors=[BL, GR, OR, RD]), clear=True),
        B('Fire the pots together in an open pit kiln. Place the dry pots in a pit, cover them with dry wood and grass, and burn them for some hours. Work as a team and observe fire safety: have water and sand ready and keep a safe distance.', head('Firing in a pit'), steps(['pots in a pit, covered with fuel', 'burn for some hours', 'cool slowly before touching', 'fire safety: water and sand'], 200, 225, dy=80, s=46, colors=[BL, GR, OR, RD]), clear=True),
    ])
    c = board('Making a frame loom', [
        B('A loom is a frame that holds the threads tight for weaving. A simple frame loom is made from four pieces of wood joined at the corners with mitre joints, with nails set at equal spaces along the top and bottom to hold the warp threads.', head('A frame loom'), *loom(), steps(['wooden frame, mitre joints', 'nails at equal spaces', 'top and bottom'], 700, 250, dy=70, s=36, colors=[BL, GR, OR]), clear=True),
        B('Make the frame: measure and mark the pieces, cut the ends at 45 degrees with a saw, glue and nail the corners to form right angles, then mark equal spaces on the top and bottom and hammer in the nails halfway. Use the tools with care.', head('Make the frame'), steps(['measure and mark equal pieces', 'cut the ends at 45 degrees', 'glue and nail the corners', 'mark equal spaces, hammer nails'], 200, 225, dy=80, s=46, colors=[BL, GR, OR, Y]), clear=True),
        B('Warp the loom. Tie the thread to the first nail at the top, take it down to the nail below, around it and back up to the next nail, and so on, keeping it tight. The vertical threads are called the warp.', head('Warp the loom'), *loom(), W('warp threads', 700, 280, s=44, c=BL, k='center'), W('keep them tight', 700, 350, s=36, c=GR, k='center'), clear=True),
    ])
    d = board('2/1 twill weaving', [
        B('To weave, a thread called the weft goes across, over and under the warp threads. In a plain weave it goes over one and under one. In a 2/1 twill, the weft goes over two warp threads and under one.', head('The weft'), W('2/1 twill', 640, 230, s=76, c=Y, k='center'), steps(['weft goes over 2 warp threads', 'then under 1', 'repeat across the row'], 640, 340, dy=70, s=44, colors=[OR, BL, GR], k='center'), clear=True),
        B('On the next row, start one warp thread further along. This shift of one thread on each row makes the pattern of diagonal lines that is the sign of a twill. Pack each row down firmly with a comb or a fork.', head('The diagonal pattern'), *twill(), steps(['next row: shift by one', 'diagonal lines appear', 'pack each row down'], 130, 240, dy=80, s=40, colors=[BL, GR, OR]), clear=True),
        B('Weave across, keeping the edges straight and not pulling the weft too tight, which narrows the cloth. When the fabric is long enough, tie off the ends and cut the cloth from the loom. Weaving interlaces the weft through the warp.', head('Finish the fabric'), steps(['keep edges straight', 'do not pull the weft too tight', 'tie off and remove from the loom', 'weaving = weft interlaced with warp'], 200, 225, dy=80, s=44, colors=[BL, GR, OR, Y]), clear=True),
    ])
    e = board('Display and critique', [
        B('Display your pottery and woven articles and talk about them. Say how you made them and what you learnt. Critique means saying what is good and what could be better, kindly and honestly, with reasons.', head('Display and talk'), steps(['display the articles', 'say how you made them', 'critique: kind and honest'], 200, 240, dy=95, s=50, colors=[BL, GR, OR]), clear=True),
        B('Look at the shape, the smoothness and the patterns of the pots. For the cloth, look at the evenness of the weave, the straight edges and the twill pattern. Value indigenous crafts, because they carry our culture and skills.', head('What to look at'), steps(['pots: shape, smoothness, patterns', 'cloth: even weave, straight edges', 'value our indigenous crafts'], 200, 240, dy=95, s=46, colors=[BL, GR, OR]), clear=True),
    ])
    return {'t1': [a], 't2': [b], 't3': [c], 't4': [d], 't5': [e]}

def practice():
    return {'t1': [ORDER('Put the steps of preparing clay in order', ['Source the clay', 'Remove stones and roots', 'Dry and crush it, then add water', 'Knead and wedge to remove air bubbles', 'Roll coils of even thickness']),
                   SCEN('Why wedge?', 'Why must clay be wedged before making a pot?', ('To remove air bubbles that could make the pot burst in the fire', 'Correct! Air trapped in clay expands when heated.'), [('To make the clay colourful', 'Wedging does not add colour.'), ('To make it dry faster', 'Wedging does not dry the clay.')])],
            't2': [ORDER('Put the steps of making a coil pot in order', ['Roll coils and make a flat base', 'Coil on coil, scratching and wetting the joins', 'Smoothen the inside and outside', 'Incise a pattern when leather hard', 'Dry in the shade, then fire in a pit']),
                   SORT('Is it a safe or unsafe practice?', [('s', 'Safe'), ('u', 'Unsafe')], [('Dry the pot completely before firing', 's'), ('Have water and sand ready near the fire', 's'), ('Fire a damp pot', 'u'), ('Stand very close to the burning pit', 'u')]),
                   ACT('Coil pot', 'Model a vessel with coils.', ['Prepare clay: remove stones, knead and wedge it.', 'Roll even coils and build a pot on a flat base.', 'Join and smooth the coils, then incise a pattern.', 'Dry it in the shade for firing later.'], 'Fire only with a teacher, with water and sand ready.')],
            't3': [MATCH('Match each loom word to its meaning', [('Warp', 'Threads running up and down'), ('Weft', 'Thread going across, over and under'), ('Mitre joint', 'Ends cut at 45 degrees to make a right angle'), ('Loom', 'A frame that holds threads tight')]),
                   ORDER('Put the steps of making a frame loom in order', ['Measure and mark the wood', 'Cut the ends at 45 degrees', 'Glue and nail the corners', 'Mark equal spaces and hammer in the nails', 'Tie the warp threads between the nails'])],
            't4': [ORDER('Put the steps of weaving a 2/1 twill in order', ['Warp the loom with tight thread', 'Pass the weft over two and under one', 'Start the next row one thread further along', 'Pack each row down', 'Tie off and remove the cloth']),
                   SORT('Is it plain weave or 2/1 twill?', [('p', 'Plain weave'), ('t', '2/1 twill')], [('Over one, under one', 'p'), ('Over two, under one', 't'), ('Diagonal lines in the cloth', 't'), ('No shifting of the pattern', 'p')]),
                   ACT('Weave a fabric', 'Weave a small fabric in 2/1 twill.', ['Warp the loom, keeping the threads tight.', 'Weave over two, under one, shifting one thread each row.', 'Pack the rows and keep the edges straight.', 'Tie off the ends and remove the cloth.'], 'Take care with nails and tools.')],
            't5': [SCEN('Giving a critique', 'A friend\'s woven cloth has uneven edges. How should you comment?', ('Say what you like, and kindly suggest keeping the edges straighter', 'Correct! A good critique is kind, honest and helpful.'), [('Say it is useless', 'That is unkind.'), ('Say nothing is wrong', 'Honest, kind feedback helps improvement.')])]}

def revision():
    RV, EX = {}, {}
    RV['t1'] = [Q('Why is clay the preferred material for pottery, and how is the coil technique done?', UL('Clay is <b>easy to shape</b> when wet, <b>found in many places</b> and becomes <b>hard and waterproof</b> when fired.'), OL('Source clay and <b>remove impurities</b> (stones, roots).', 'Dry, crush, add water, then <b>knead and wedge</b> to remove air bubbles.', 'Roll <b>coils of even thickness</b>.'), kiq=True)]
    EX['t1'] = [('Give two reasons why clay is preferred for pottery. (2 marks)', 'Easy to shape; becomes hard when fired.')]
    RV['t2'] = [Q('How do we model a vessel using the coil method?', DIA('flow', 'Making a coil pot', steps=['Make a flat base and coils', 'Coil on coil; scratch, wet, press', 'Smoothen inside and outside', 'Incise a pattern when leather hard', 'Dry in the shade', 'Fire in an open pit kiln'], col='o'), P('Observe <b>fire safety</b>: water and sand ready, safe distance, never fire a damp pot.'))]
    EX['t2'] = [('Describe how coils are joined. (3 marks)', 'Scratch, wet, press together and smooth the join.')]
    RV['t3'] = [Q('How do we make a frame loom?', OL('Cut four pieces of wood; <b>mitre</b> the ends at 45 degrees.', 'Glue and nail the corners to make right angles.', 'Mark <b>equal spaces</b> top and bottom and hammer in nails.', 'Tie the <b>warp</b> thread around the nails, keeping it tight.'))]
    EX['t3'] = [('What is the purpose of nails on a frame loom? (1 mark)', 'To hold the warp threads.')]
    RV['t4'] = [Q('How is a fabric woven using 2/1 twill?', TB(['Word', 'Meaning'], ['Warp', 'Threads running up and down'], ['Weft', 'Thread going across'], ['2/1 twill', 'Weft over two warp threads, under one; shift one thread each row']), P('The <b>diagonal lines</b> are the sign of a twill. Pack each row down and keep the edges straight.'), kiq=True)]
    EX['t4'] = [('Describe the 2/1 twill weave. (3 marks)', 'Weft goes over two warps and under one, shifting by one thread each row, making diagonal lines.')]
    RV['t5'] = [Q('How do we display and critique woven articles?', UL('<b>Display</b> the work and say how you made it.', '<b>Critique</b> kindly and honestly: say what is good and what could improve.', '<b>Value</b> indigenous crafts as part of our culture.'))]
    EX['t5'] = [('Why is it important to value indigenous crafts? (2 marks)', 'They carry our culture and skills and can earn an income.')]
    return RV, EX

def quiz():
    T = [o[1] for o in OUT]; Q_ = {}
    Q_['t1'] = [mcq(T[0], 'Wedging clay removes:', 'Air bubbles', ['Colour', 'Water only', 'Weight']), mcq(T[0], 'Clay is preferred for pottery because it:', 'Hardens when fired', ['Never changes', 'Is a metal', 'Dissolves in water for ever']), mcq(T[0], 'A coil is a:', 'Rope of clay', ['Piece of cloth', 'Kind of kiln', 'Pot lid']), tf(T[0], 'Impurities such as stones should be removed from clay.', True)]
    Q_['t2'] = [mcq(T[1], 'To join coils we:', 'Scratch, wet and press them', ['Just place them', 'Dry them first', 'Paint them']), mcq(T[1], 'Incising means:', 'Cutting patterns into the clay', ['Painting', 'Firing', 'Kneading']), mcq(T[1], 'Pots are fired in an:', 'Open pit kiln', ['Fridge', 'Freezer', 'Oven of ice']), tf(T[1], 'A damp pot should not be fired.', True)]
    Q_['t3'] = [mcq(T[2], 'In weaving the warp threads run:', 'Up and down', ['Across', 'Diagonally only', 'In circles']), mcq(T[2], 'A mitre joint is cut at:', '45 degrees', ['90 degrees', '10 degrees', '180 degrees']), mcq(T[2], 'The nails on a frame loom hold the:', 'Warp threads', ['Weft only', 'Hammer', 'Cloth shop sign']), tf(T[2], 'Nails are set at equal spaces.', True)]
    Q_['t4'] = [mcq(T[3], 'In 2/1 twill the weft goes:', 'Over two and under one', ['Over one and under one', 'Under two and over two', 'Over three always']), mcq(T[3], 'A twill shows:', 'Diagonal lines', ['Dots only', 'A plain surface', 'Stripes across only']), mcq(T[3], 'Weft is the thread going:', 'Across', ['Up and down', 'Nowhere', 'Under the floor']), tf(T[3], 'Each row of a twill starts one thread further along.', True)]
    Q_['t5'] = [mcq(T[4], 'A good critique is:', 'Kind and honest', ['Rude', 'Silent', 'Only praise']), tf(T[4], 'Indigenous crafts are part of our culture.', True)]
    return Q_

def module():
    NT, PR, (RV, EX), QZ = notes(), practice(), revision(), quiz()
    import artsx
    O2, NT, PR, RV, EX, QZ = combine(OUT, NT, PR, RV, EX, QZ, artsx.exts(ID, len(OUT)))
    return assemble(ID, TITLE, KIQ, O2, GLOSS, NT, PR, RV, EX, QZ, [('A fine earth used for pots', 'clay'), ('A rope of clay', 'coil'), ('Threads running up and down', 'warp'), ('Thread going across', 'weft'), ('A weave with diagonal lines', 'twill')], hero='zuri')
