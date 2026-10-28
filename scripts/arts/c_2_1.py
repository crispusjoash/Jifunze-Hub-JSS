"""Grade 9 Creative Arts and Sports 2.1 Drawing and Painting (KICD design: 8 lessons)."""
import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from artmod import *

ID, TITLE = '2-1', 'Drawing and Painting'
KIQ = ['Why is colour classification important in painting?', 'How does colour affect the mood?']
OUT = [('a', 'Discuss harmony and unity in a picture'), ('b', 'Classify analogous colours on a colour wheel for painting'), ('c', 'Illustrate a colour gradation strip for colour harmony'), ('d', 'Paint a scenery composition to express harmony and unity'), ('e', 'Appreciate own and others pictures')]
GLOSS = [('Harmony', 'Colours, shapes or lines that look good together in one picture.'), ('Unity', 'The feeling that all the parts of a picture belong together.'), ('Analogous colours', 'Colours that sit next to each other on the colour wheel, such as yellow, yellow-green and green.'), ('Colour wheel', 'A circle that shows colours in the order of the rainbow.'),
         ('Gradation', 'A smooth change from one colour or tone to another.'), ('Warm colours', 'Reds, oranges and yellows, which feel lively and warm.'), ('Cool colours', 'Blues, greens and violets, which feel calm and cool.'), ('Texture', 'How a surface looks or feels, such as rough, smooth or dotted.'), ('Wash', 'A thin, watery layer of paint brushed over a large area.')]
HUES = ['#f5d90a', '#f7b500', '#f28c18', '#ea5a1f', '#d62828', '#b5179e', '#7b2cbf', '#3a56d4', '#2a8fe0', '#18a999', '#2eab4f', '#9acd32']
NAMES = ['yellow', 'yellow-orange', 'orange', 'red-orange', 'red', 'red-violet', 'violet', 'blue-violet', 'blue', 'blue-green', 'green', 'yellow-green']

def WEDGE(cx, cy, r, a0, a1, fill, r0=0):
    """a ring segment from angle a0 to a1 (degrees, clockwise from the top) filled with a colour"""
    n = 8; pts = [(cx + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)), cy - r * math.cos(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
    inner = [(cx + r0 * math.sin(math.radians(a1 - (a1 - a0) * i / n)), cy - r0 * math.cos(math.radians(a1 - (a1 - a0) * i / n))) for i in range(n + 1)] if r0 else [(cx, cy)]
    return PG(pts + inner, WH, fill=fill)
def wheel(cx=330, cy=300, r=165, r0=55, hi=()):
    return [WEDGE(cx, cy, r, i * 30, (i + 1) * 30, HUES[i], r0) for i in range(12)]
def strip(x, y, w, h, c0, c1, n=6):
    def mix(i): return '#%02x%02x%02x' % tuple(int(int(c0[k:k + 2], 16) + (int(c1[k:k + 2], 16) - int(c0[k:k + 2], 16)) * i / (n - 1)) for k in (1, 3, 5))
    return [PG([(x + i * w / n, y), (x + (i + 1) * w / n, y), (x + (i + 1) * w / n, y + h), (x + i * w / n, y + h)], WH, fill=mix(i)) for i in range(n)]
def scenery(x0=60, y0=160, w=520, h=300, parts=6):
    """a simple landscape: sky, sun, hills, a tree and the sea"""
    o = [LN((x0, y0 + h * 0.55), (x0 + w, y0 + h * 0.55), BL, width=4), CI(x0 + w * 0.78, y0 + h * 0.22, 36, Y, fill='#f7b500'),
         LN((x0, y0 + h * 0.55), (x0 + w * 0.3, y0 + h * 0.3), GR, width=5, ctrl=(x0 + w * 0.1, y0 + h * 0.3)), LN((x0 + w * 0.3, y0 + h * 0.3), (x0 + w * 0.62, y0 + h * 0.55), GR, width=5, ctrl=(x0 + w * 0.5, y0 + h * 0.3)),
         LN((x0 + w * 0.12, y0 + h * 0.95), (x0 + w * 0.12, y0 + h * 0.62), OR, width=6), CI(x0 + w * 0.12, y0 + h * 0.5, 34, GR, fill='#2eab4f')]
    for i in range(4): o.append(LN((x0 + w * (0.2 + 0.2 * i), y0 + h * (0.72 + 0.05 * (i % 2))), (x0 + w * (0.3 + 0.2 * i), y0 + h * (0.72 + 0.05 * (i % 2))), BL, width=4, ctrl=(x0 + w * (0.25 + 0.2 * i), y0 + h * (0.68 + 0.05 * (i % 2)))))
    return o[:parts + 6] if parts < 6 else o

def notes():
    a = board('Harmony and unity', [
        B('Harmony means the parts of a picture look good together. Unity means the whole picture feels like one piece. Artists get harmony and unity by repeating colours, shapes and textures, instead of using many different ones.', head('Harmony and unity'), steps(['harmony: parts look good together', 'unity: the picture feels like one', 'repeat colours, shapes, texture'], 160, 240, dy=95, s=48, colors=[BL, GR, OR]), clear=True),
        B('Look at this scene. The green of the hills is repeated in the tree. The blue of the sea matches the blue of the sky. A few colours used again and again give the picture unity.', head('A harmonious scene'), *scenery(), W('repeat green', 880, 250, s=44, c=GR, k='center'), W('repeat blue', 880, 330, s=44, c=BL, k='center'), W('few colours = unity', 880, 410, s=44, c=Y, k='center'), clear=True),
    ])
    b = board('The colour wheel', [
        B('The colour wheel shows twelve colours in the order of the rainbow. Reds, oranges and yellows are the warm colours. Greens, blues and violets are the cool colours.', head('Colour wheel'), *wheel(), W('warm', 620, 200, s=48, c=OR, k='center'), W('cool', 620, 400, s=48, c=BL, k='center'), clear=True),
        B('Analogous colours sit next to each other on the wheel. Yellow, yellow-green and green are analogous. Blue, blue-green and green are analogous too. They mix smoothly, so pictures painted with them have colour harmony.', head('Analogous colours'), *wheel(), W('yellow, yellow-green, green', 850, 250, s=38, c=GR, k='center'), W('blue, blue-green, green', 850, 330, s=38, c=BL, k='center'), W('neighbours on the wheel', 850, 410, s=40, c=Y, k='center'), clear=True),
        B('Colour also changes mood. Warm colours feel lively and energetic. Cool colours feel calm and peaceful. Choose colours that match the feeling you want the picture to show.', head('Colour and mood'), W('WARM', 330, 220, s=60, c=OR, k='center'), W('lively, energetic', 330, 300, s=44, c=OR, k='center'), W('COOL', 950, 220, s=60, c=BL, k='center'), W('calm, peaceful', 950, 300, s=44, c=BL, k='center'), clear=True),
    ])
    c = board('A colour gradation strip', [
        B('A gradation is a smooth change from one colour to another. To paint a strip, draw six boxes in a row. Paint the first box yellow. Then add a little more green to the yellow each time, ending with green.', head('Gradation strip'), *strip(140, 190, 1000, 120, '#f5d90a', '#2eab4f'), W('yellow', 190, 360, s=44, c=Y, k='center'), W('yellow-green', 640, 360, s=44, c=GR, k='center'), W('green', 1090, 360, s=44, c=GR, k='center'), clear=True),
        B('Use a pair of analogous colours, wash the brush between mixes, and keep the steps even. A smooth gradation shows colour harmony. Try another strip with blue and green.', head('Make it smooth'), *strip(140, 190, 1000, 100, '#2a8fe0', '#2eab4f'), steps(['pick two neighbours on the wheel', 'add a little more each step', 'wash the brush between mixes'], 200, 350, dy=52, s=40, colors=[BL, GR, OR]), clear=True),
    ])
    d = board('Painting a scenery composition', [
        B('Paint a scenery inspired by a place near you, such as a sea scape or a landscape. First sketch the composition lightly with a pencil: where the horizon is, the hills, the trees and the sun.', head('Sketch first'), *scenery(parts=3), steps(['choose a place near you', 'sketch lightly in pencil', 'place the horizon'], 760, 240, dy=80, s=44, colors=[BL, GR, OR]), clear=True),
        B('Paint a thin wash with long brush strokes to make the background, like the sky and the sea. Let it dry. Then use dabbing with a short brush to add texture to the trees and the hills.', head('Wash and dabbing'), *scenery(), steps(['thin wash: sky, sea', 'let it dry', 'dab leaves, hills'], 660, 240, dy=80, s=42, colors=[BL, GR, OR]), clear=True),
        B('Keep to analogous colours so the picture has harmony. Repeat colours and textures across the picture for unity. Then display it in your portfolio so friends can give feedback.', head('Finish and display'), steps(['use analogous colours', 'repeat colours and texture', 'display in your portfolio'], 200, 240, dy=95, s=54, colors=[BL, GR, OR]), clear=True),
    ])
    e = board('Appreciating pictures', [
        B('When you look at your own work and the work of others, be kind and honest. Say two things you like and one thing that could be better. Ask how the artist made the effect. Every picture shows someone is trying.', head('Give feedback'), steps(['two things I like', 'one thing to improve', 'ask how it was made', 'respect every artist'], 220, 225, dy=80, s=50, colors=[GR, OR, BL, Y]), clear=True),
    ])
    return {'t1': [a], 't2': [b], 't3': [c], 't4': [d], 't5': [e]}

def practice():
    return {'t1': [MATCH('Match each term to its meaning', [('Harmony', 'Parts of a picture look good together'), ('Unity', 'The whole picture feels like one piece'), ('Texture', 'How a surface looks or feels'), ('Wash', 'A thin watery layer of paint')]),
                   SCEN('A messy picture', 'Amina used ten very different colours and many shapes in one picture. It looks confusing. How can she give it unity?', ('Use fewer colours and repeat them and the shapes', 'Correct! Repeating colours and shapes gives unity.'), [('Add even more colours', 'More colours make it more confusing.'), ('Paint over everything in black', 'That hides the picture and does not create harmony.')])],
            't2': [SORT('Is each colour warm or cool?', [('w', 'Warm'), ('c', 'Cool')], [('Red', 'w'), ('Orange', 'w'), ('Yellow', 'w'), ('Blue', 'c'), ('Green', 'c'), ('Violet', 'c')]),
                   SORT('Are these colours analogous (neighbours on the wheel)?', [('y', 'Analogous'), ('n', 'Not analogous')], [('Yellow, yellow-green, green', 'y'), ('Blue, blue-green, green', 'y'), ('Red, red-orange, orange', 'y'), ('Red, green, violet', 'n'), ('Yellow, blue, red', 'n')]),
                   SCEN('Choosing the mood', 'You are painting a quiet, peaceful evening by the lake. Which colours should you mostly use?', ('Cool colours such as blues and greens', 'Correct! Cool colours feel calm and peaceful.'), [('Bright reds and oranges', 'Those are warm and lively, not quiet.'), ('Any colours, mood does not change', 'Colour strongly affects the mood of a picture.')])],
            't3': [ORDER('Put the steps of making a gradation strip in order', ['Draw six boxes in a row', 'Paint the first box with the first colour', 'Add a little of the second colour for the next box', 'Keep adding more each step', 'Finish with the second colour']),
                   ACT('Gradation strips', 'Paint a gradation strip.', ['Choose two analogous colours.', 'Paint six boxes, changing smoothly from one colour to the other.', 'Compare your strip with a partner. Whose is smoother?'], 'Wash brushes in water, not in your mouth, and keep paint off your face.')],
            't4': [ORDER('Put the steps of painting a scenery composition in order', ['Choose a place and sketch it lightly', 'Paint a thin wash for the background', 'Let the wash dry', 'Dab on texture with a short brush', 'Display it in your portfolio']),
                   ACT('Paint a scenery', 'Paint a scenery of your surroundings.', ['Sketch a sea scape or landscape lightly in pencil.', 'Paint a thin wash with long brush strokes for the background.', 'Dab texture on trees and hills.', 'Use analogous colours and repeat them for unity.'], 'Cover the table and keep water away from electric sockets.')],
            't5': [SCEN('Giving feedback', 'A friend shows you a painting that you do not like very much. What do you say?', ('Say what you like, suggest one improvement kindly', 'Correct! Kind, honest feedback helps artists grow.'), [('It is ugly', 'That is unkind and does not help.'), ('Say nothing and walk away', 'Feedback helps both of you learn.')]),
                   ACT('Portfolio display', 'Display your work for peer feedback.', ['Put your painting in your working portfolio.', 'Walk around and look at two other pictures.', 'Give each artist two likes and one wish.'])]}

def revision():
    RV, EX = {}, {}
    RV['t1'] = [Q('How do we get harmony and unity in a picture?', UL('<b>Harmony</b>: the parts of the picture look good together.', '<b>Unity</b>: the whole picture feels like one piece.', 'Get them by <b>repeating colours, shapes and textures</b> and using a limited set of colours.'))]
    EX['t1'] = [('Explain how an artist can give a picture unity. (3 marks)', 'By repeating the same colours, shapes and textures across the picture.')]
    RV['t2'] = [Q('Why is colour classification important in painting, and how does colour affect mood?', DIA('shapes', 'The colour wheel: analogous colours are neighbours', h=250, items=[{'k': 'circle', 'x': 220, 'y': 125, 'r': 95, 'c': 'b'}, {'k': 'circle', 'x': 220, 'y': 125, 'r': 30, 'c': 'b'}, {'k': 'text', 'x': 220, 'y': 125, 't': 'wheel', 'fs': 13}, {'k': 'text', 'x': 400, 'y': 70, 't': 'warm: red, orange, yellow', 'c': 'o', 'fs': 14}, {'k': 'text', 'x': 400, 'y': 130, 't': 'cool: blue, green, violet', 'c': 'b', 'fs': 14}, {'k': 'text', 'x': 400, 'y': 190, 't': 'analogous = neighbours', 'c': 'g', 'fs': 14}]), TB(['Group', 'Colours', 'Mood'], ['Warm', 'Red, orange, yellow', 'Lively, energetic'], ['Cool', 'Blue, green, violet', 'Calm, peaceful']), P('<b>Analogous colours</b> are next to each other on the wheel, e.g. yellow, yellow-green and green. Using them gives <b>colour harmony</b>.'), kiq=True)]
    EX['t2'] = [('Name three analogous colours. (3 marks)', 'Yellow, yellow-green and green (any three neighbours).'), ('State the mood of warm colours. (1 mark)', 'Lively and energetic.')]
    RV['t3'] = [Q('How do we paint a colour gradation strip?', OL('Draw six boxes in a row.', 'Choose two <b>analogous colours</b>.', 'Paint the first box, then add a little more of the second colour in each box.', 'End with the second colour, keeping steps even.'), P('A smooth gradation shows <b>colour harmony</b>.'))]
    EX['t3'] = [('Describe how to paint a gradation strip from yellow to green. (4 marks)', 'Six boxes; start yellow; add a little more green each time; end green.')]
    RV['t4'] = [Q('How do we paint a scenery composition that shows harmony and unity?', DIA('flow', 'Painting a scenery', steps=['Sketch a sea scape or landscape lightly', 'Paint a thin wash for the background', 'Let it dry', 'Dab on texture with a short brush', 'Display it in a portfolio'], col='b'), UL('Use <b>analogous colours</b> for harmony.', 'Repeat colours and textures for <b>unity</b>.'))]
    EX['t4'] = [('Give two techniques used to paint a scenery. (2 marks)', 'A thin wash with long brush strokes; dabbing for texture.')]
    RV['t5'] = [Q('How do we appreciate own and others pictures?', UL('Say <b>two things you like</b> and <b>one thing to improve</b>.', 'Ask how the effect was made and <b>respect</b> every artist.', 'Display work in a <b>portfolio</b> for peer feedback.'))]
    EX['t5'] = [('Why do artists display their work for peer feedback? (2 marks)', 'To learn what works and how to improve.')]
    return RV, EX

def quiz():
    T = [o[1] for o in OUT]; Q_ = {}
    Q_['t1'] = [mcq(T[0], 'Unity in a picture means:', 'All parts feel like one piece', ['Every part is different', 'Only one colour is allowed', 'The picture is small']), mcq(T[0], 'We get harmony by:', 'Repeating colours and shapes', ['Using every colour', 'Avoiding repetition', 'Painting very fast']), tf(T[0], 'Repeating colours can help a picture look united.', True)]
    Q_['t2'] = [mcq(T[1], 'Analogous colours are:', 'Neighbours on the colour wheel', ['Opposite each other', 'Only black and white', 'Any three colours']), mcq(T[1], 'Which is a warm colour?', 'Orange', ['Blue', 'Green', 'Violet']), mcq(T[1], 'Cool colours feel:', 'Calm', ['Angry', 'Noisy', 'Hot']), mcq(T[1], 'Yellow, yellow-green and green are:', 'Analogous', ['Complementary', 'Opposite', 'Neutral']), tf(T[1], 'Colour can change the mood of a picture.', True)]
    Q_['t3'] = [mcq(T[2], 'A gradation is:', 'A smooth change from one colour to another', ['A sudden change', 'A black outline', 'A rough texture']), mcq(T[2], 'For a gradation strip we use:', 'Two analogous colours', ['Ten random colours', 'Only black', 'No paint']), tf(T[2], 'We wash the brush between mixes.', True)]
    Q_['t4'] = [mcq(T[3], 'A thin wash is used to paint the:', 'Background', ['Smallest details only', 'Frame', 'Signature']), mcq(T[3], 'Dabbing with a short brush makes:', 'Texture', ['A smooth wash', 'An outline', 'A gradation']), mcq(T[3], 'First we should:', 'Sketch lightly in pencil', ['Paint thickly', 'Display the picture', 'Cut the paper']), tf(T[3], 'A scenery can be inspired by our surroundings.', True)]
    Q_['t5'] = [mcq(T[4], 'Good feedback is:', 'Kind and honest', ['Rude', 'Silent', 'Only praise with no detail']), tf(T[4], 'We should respect every artist.', True)]
    return Q_

def module():
    NT, PR, (RV, EX), QZ = notes(), practice(), revision(), quiz()
    import artsx
    O2, NT, PR, RV, EX, QZ = combine(OUT, NT, PR, RV, EX, QZ, artsx.exts(ID, len(OUT)))
    return assemble(ID, TITLE, KIQ, O2, GLOSS, NT, PR, RV, EX, QZ, [('Parts of a picture look good together', 'harmony'), ('Colours next to each other on the wheel', 'analogous'), ('A smooth change from one colour to another', 'gradation'), ('A thin watery layer of paint', 'wash'), ('How a surface looks or feels', 'texture')], hero='zuri')
