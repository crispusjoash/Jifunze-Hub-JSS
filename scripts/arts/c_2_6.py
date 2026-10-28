"""Grade 9 Creative Arts and Sports 2.6 Photography (KICD design: 8 lessons)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from artmod import *

ID, TITLE = '2-6', 'Photography'
KIQ = ['Which ethical issues should be considered in photography?']
OUT = [('a', 'Identify different viewpoints in photography'), ('b', 'Take photographs of a scenery from a chosen viewpoint for a showcase'), ('c', 'Present the photographs for appreciation')]
GLOSS = [('Viewpoint', 'The position from which a photograph is taken.'), ('Bird\'s eye view', 'A high viewpoint, looking down on the subject from above.'), ('Normal view', 'A viewpoint at eye level, how we usually see things.'), ('Worm\'s eye view', 'A low viewpoint, looking up at the subject from near the ground.'), ('Scenic point', 'A place with a beautiful view, such as a hill, a lake or a building.'),
         ('Caption', 'A short line of words that explains a photograph.'), ('Consent', 'Agreeing, or giving permission, for your picture to be taken or shown.'), ('Composition', 'How the things in a photograph are arranged.'), ('Netiquette', 'Polite and safe behaviour when using digital devices and the internet.')]

def views(cx=640):
    o = [PG([(cx - 40, 440), (cx + 40, 440), (cx + 40, 250), (cx - 40, 250)], WH, fill='#8c6a3f'), PG([(cx - 55, 250), (cx + 55, 250), (cx, 200)], WH, fill='#c0392b'), GROUND(110, 1170, 440)]
    eyes = [((330, 200), 'bird\'s eye', BL, (cx - 55, 260)), ((330, 340), 'normal', GR, (cx - 40, 340)), ((330, 440), 'worm\'s eye', OR, (cx - 40, 350))]
    for (x, y), t, c, tgt in eyes:
        o += [CI(x, y, 14, c), LN((x + 14, y), tgt, c, width=3), W(t, x - 105, y + 10, s=34, c=c, k='center')]
    return o

def notes():
    a = board('Viewpoints in photography', [
        B('A viewpoint is the place from which a photograph is taken. Changing the viewpoint changes how the subject looks. The three main viewpoints are the bird\'s eye view, the normal view and the worm\'s eye view.', head('Three viewpoints'), *views(), clear=True),
        B('Bird\'s eye view is taken from high above, looking down, so the subject looks small and we see a wide area, such as a town from a hill. Use it to show layout and how things are arranged.', head('Bird\'s eye view'), steps(['taken from high above', 'looking down on the subject', 'wide area, shows layout', 'e.g. a town from a hill'], 200, 225, dy=80, s=48, colors=[BL, GR, OR, Y]), clear=True),
        B('Normal view is at eye level, just as we see things every day. Worm\'s eye view is taken from near the ground, looking up, so tall things like buildings and trees look big and powerful. Choose the view to match the feeling you want.', head('Normal and worm\'s eye views'), W('NORMAL', 330, 210, s=52, c=GR, k='center'), steps(['eye level', 'natural, everyday look'], 330, 290, dy=60, s=36, colors=[GY, GY], k='center'), W('WORM\'S EYE', 950, 210, s=52, c=OR, k='center'), steps(['low, looking up', 'tall things look big'], 950, 290, dy=60, s=36, colors=[GY, GY], k='center'), clear=True),
        B('Scenic points are good places to take photographs: geographical features such as hills, lakes, rivers and rocks, and buildings. Walk around your surroundings, explore from several viewpoints and choose the most beautiful scene to show Kenya.', head('Scenic points'), steps(['hills, lakes, rivers, rocks', 'buildings and landmarks', 'walk, explore, compare views'], 200, 240, dy=95, s=50, colors=[BL, GR, OR]), clear=True),
    ])
    b = board('Taking photographs', [
        B('Before you take a photograph, look at the scene. Decide on the viewpoint, the main subject and what to leave out. Keep the camera steady, and think about the light, the sky and what is in the foreground.', head('Look first'), steps(['choose the viewpoint', 'choose the main subject', 'leave out clutter', 'steady hands, good light'], 200, 225, dy=80, s=48, colors=[BL, GR, OR, Y]), clear=True),
        B('Take several photographs of the same scene from different viewpoints and with different arrangements, then compare them. Taking photographs inspired by the environment helps us notice and appreciate beautiful places in Kenya.', head('Take several'), steps(['same scene, different views', 'vary the arrangement', 'compare and choose', 'appreciate our environment'], 200, 225, dy=80, s=46, colors=[BL, GR, OR, Y]), clear=True),
        B('Think about ethics. Ask permission before photographing people, and respect their privacy and culture. Do not photograph in unsafe or restricted places, do not harm animals or plants, and never use a photograph to hurt or mislead anyone.', head('Ethical issues'), steps(['ask permission: consent', 'respect privacy and culture', 'stay safe, no restricted places', 'do not harm or mislead'], 200, 225, dy=80, s=46, colors=[Y, BL, OR, RD]), clear=True),
    ])
    c = board('Presenting photographs', [
        B('Select your best photographs and store them in an e-folder on the device. Arrange them in a sensible order, for example from far views to near views, so the story is clear to the audience.', head('Select and arrange'), steps(['select the best photographs', 'store them in an e-folder', 'arrange them in order', 'make a slide show'], 200, 225, dy=80, s=48, colors=[BL, GR, OR, Y]), clear=True),
        B('Write a caption for each photograph. A caption says what and where the picture is, and may say who took it. Keep captions short and true. Then present your photographs and listen to your classmates\' feedback.', head('Captions and feedback'), steps(['caption: what and where', 'short and true', 'present to the class', 'give feedback fairly'], 200, 225, dy=80, s=48, colors=[Y, BL, GR, OR]), clear=True),
        B('Use digital devices responsibly. Follow netiquette, share only photographs you have permission to share, and save your work safely. Be kind in the way you comment on others\' pictures.', head('Digital responsibility'), steps(['follow netiquette', 'share with permission', 'save work safely', 'kind comments'], 200, 225, dy=80, s=48, colors=[BL, GR, OR, PK]), clear=True),
    ])
    return {'t1': [a], 't2': [b], 't3': [c]}

def practice():
    return {'t1': [MATCH('Match each viewpoint to its description', [('Bird\'s eye view', 'From high above, looking down'), ('Normal view', 'At eye level'), ('Worm\'s eye view', 'From low down, looking up')]),
                   SORT('Which viewpoint would you use?', [('b', 'Bird\'s eye'), ('n', 'Normal'), ('w', 'Worm\'s eye')], [('To show a whole town from a hill', 'b'), ('To make a tall tree look powerful', 'w'), ('A friendly portrait at eye level', 'n'), ('To show the layout of a school compound', 'b')])],
            't2': [SCEN('May I take your picture?', 'You see an elderly woman selling vegetables and want a photograph of her. What should you do?', ('Ask her politely for permission first', 'Correct! Consent and respect are ethical rules in photography.'), [('Take it quickly without asking', 'People have the right to privacy and consent.'), ('Take it and show everyone online at once', 'Never share a picture without permission.')]),
                   ACT('Scenery photographs', 'Photograph a scenery from different viewpoints.', ['Walk in your surroundings and choose a scenic point.', 'Take one photograph from a bird\'s eye, a normal and a worm\'s eye view.', 'Compare them and decide which shows the scene best.', 'Remember to ask permission if a person is in the picture.'], 'Stay safe: do not climb high or go near roads or water.')],
            't3': [ORDER('Put the steps of presenting photographs in order', ['Select your best photographs', 'Store them in an e-folder', 'Arrange them in a sensible order', 'Write a caption for each', 'Present and take feedback']),
                   ACT('Photo showcase', 'Present your photographs.', ['Make a slide show of your best three photographs.', 'Write a short, true caption for each.', 'Present to the class and give kind feedback to others.'])]}

def revision():
    RV, EX = {}, {}
    RV['t1'] = [Q('What are the viewpoints in photography?', TB(['Viewpoint', 'Where the camera is', 'Effect'], ['Bird\'s eye', 'High above, looking down', 'Wide area, subject looks small'], ['Normal', 'At eye level', 'Natural everyday look'], ['Worm\'s eye', 'Low, looking up', 'Tall things look big and powerful']), P('Scenic points include hills, lakes, rivers, rocks and buildings.'))]
    EX['t1'] = [('Name the three viewpoints in photography. (3 marks)', 'Bird\'s eye, normal and worm\'s eye.')]
    RV['t2'] = [Q('How do we take photographs of a scenery, and which ethical issues should we consider?', OL('Choose a scenic point and a <b>viewpoint</b>.', 'Choose the main subject; keep the camera steady.', 'Take several photographs from different viewpoints and compare.'), UL('Ask <b>permission</b> (consent) before photographing people.', 'Respect <b>privacy and culture</b>.', 'Stay <b>safe</b>; do not harm animals, plants or places.', 'Never use photographs to <b>hurt or mislead</b>.'), kiq=True)]
    EX['t2'] = [('State two ethical issues in photography. (2 marks)', 'Ask permission; respect privacy.')]
    RV['t3'] = [Q('How do we present photographs?', OL('<b>Select</b> the best and store them in an e-folder.', '<b>Arrange</b> them in a sensible order.', 'Write a short, true <b>caption</b> for each.', '<b>Present</b> them and take feedback.'), P('Use digital devices responsibly: follow <b>netiquette</b> and share only with permission.'))]
    EX['t3'] = [('What is a caption? (1 mark)', 'A short line of words that explains a photograph.')]
    return RV, EX

def quiz():
    T = [o[1] for o in OUT]; Q_ = {}
    Q_['t1'] = [mcq(T[0], 'A photograph taken from high above is:', 'Bird\'s eye view', ['Worm\'s eye view', 'Normal view', 'Close-up']), mcq(T[0], 'A worm\'s eye view is taken from:', 'Low down looking up', ['High looking down', 'Eye level', 'Inside a box']), mcq(T[0], 'The normal view is taken at:', 'Eye level', ['Ground level only', 'A roof', 'The sky']), tf(T[0], 'Changing the viewpoint changes how the subject looks.', True)]
    Q_['t2'] = [mcq(T[1], 'Before photographing a person we should:', 'Ask permission', ['Hide from them', 'Take it secretly', 'Post it online']), mcq(T[1], 'Which is an ethical issue in photography?', 'Privacy', ['The colour of the camera', 'The brand name', 'The size of the memory']), tf(T[1], 'We should stay safe when taking photographs.', True), tf(T[1], 'We may use a photograph to mislead people.', False, wrong='Photographs should never be used to hurt or mislead anyone.')]
    Q_['t3'] = [mcq(T[2], 'A caption is:', 'A short line explaining a photograph', ['A frame', 'A camera setting', 'A filter']), mcq(T[2], 'We store our photographs in an:', 'E-folder', ['Envelope', 'Lunch box', 'Pocket only']), tf(T[2], 'We should follow netiquette when sharing photographs.', True)]
    return Q_

def module():
    NT, PR, (RV, EX), QZ = notes(), practice(), revision(), quiz()
    import artsx
    O2, NT, PR, RV, EX, QZ = combine(OUT, NT, PR, RV, EX, QZ, artsx.exts(ID, len(OUT)))
    return assemble(ID, TITLE, KIQ, O2, GLOSS, NT, PR, RV, EX, QZ, [('The place a photograph is taken from', 'viewpoint'), ('A view from high above', 'birds eye'), ('A view from low down', 'worms eye'), ('Words that explain a photograph', 'caption'), ('Permission to take a picture', 'consent')], hero='zuri')
