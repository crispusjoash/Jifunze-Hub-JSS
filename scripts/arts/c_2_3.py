"""Grade 9 Creative Arts and Sports 2.3 Athletics and Mosaic (KICD design: 12 lessons)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from artmod import *

ID, TITLE = '2-3', 'Athletics and Mosaic'
KIQ = ['How has long distance running benefited Kenya?', 'Why is it important to follow the phases of jumping in the triple jump?', 'How can a mosaic pictorial composition be used to improve the environment?']
OUT = [('a', 'Describe the phases in the triple jump'), ('b', 'Perform the triple jump for skill acquisition'), ('c', 'Identify long distance races in athletics'), ('d', 'Perform techniques for long distance running'), ('e', 'Explore characteristics of mosaic in sample pictures'), ('f', 'Create a mosaic pictorial composition inspired by an athletic event'), ('g', 'Acknowledge own and others efforts in athletics and mosaic')]
GLOSS = [('Triple jump', 'A field event with three connected jumps: the hop, the step and the jump.'), ('Approach', 'The run-up to the take-off board before a jump.'), ('Take-off', 'The moment the athlete leaves the ground at the board.'), ('Long distance running', 'Running races of 3 000 metres and more, which need endurance.'), ('Pacing', 'Spreading your effort evenly so you can last the whole race.'),
         ('Mosaic', 'A picture made from many small pieces (tesserae) fixed onto a surface.'), ('Support', 'The surface that a mosaic is stuck on, such as card or board.'), ('Adhesive', 'Glue that sticks the pieces to the support.'), ('Spacing', 'The small even gaps left between the pieces of a mosaic.')]

def jump_path():
    gy = 430; o = [GROUND(60, 1220, gy), PG([(1000, gy), (1220, gy), (1220, gy + 20), (1000, gy + 20)], OR, fill='#c9a86b'), W('sand pit', 1110, gy + 48, s=30, c=OR, k='center'), LN((330, gy), (330, gy - 8), WH, width=6)]
    o += [LN((200, gy - 6), (330, gy - 90), BL, width=4, ctrl=(260, gy - 100)), LN((330, gy - 90), (520, gy - 6), BL, width=4, ctrl=(430, gy - 110)), LN((520, gy - 6), (760, gy - 6), GR, width=4, ctrl=(640, gy - 100)), LN((760, gy - 6), (1010, gy - 6), OR, width=4, ctrl=(880, gy - 130))]
    return o

def notes():
    a = board('Phases of the triple jump', [
        B('The triple jump has five phases: the approach run, then three connected jumps called the hop, the step and the jump, and finally the landing in the sand pit. Each phase helps the next one.', head('Five phases'), steps(['1  approach run', '2  hop', '3  step', '4  jump', '5  landing'], 360, 215, dy=60, s=50, colors=[Y, BL, GR, OR, PK]), clear=True),
        B('Hop: take off from the board on one foot and land on the same foot. Step: push off that foot and land on the other foot. Jump: push off and fly forward, landing with both feet in the sand.', head('Hop, step and jump'), *jump_path(), W('hop', 330, 330, s=40, c=BL, k='center'), W('step', 620, 320, s=40, c=GR, k='center'), W('jump', 880, 280, s=40, c=OR, k='center'), W('board', 330, 490, s=30, c=GY, k='center'), clear=True),
        B('Why follow the phases? The correct order keeps your speed, makes the three jumps balanced, and prevents injury. A common pattern is to give the hop about 35 percent, the step about 30, and the jump about 35 percent of the distance.', head('Why follow the phases?'), steps(['keeps speed through the jumps', 'balance and good rhythm', 'longer distance', 'prevents injury'], 220, 225, dy=80, s=50, colors=[BL, GR, OR, PK]), clear=True),
    ])
    b = board('Performing the triple jump', [
        B('Start with a warm-up and easy hops. Practise the hop, step and jump on a mat or soft ground, first with a short run, then with a longer approach. Count the rhythm: hop, step, jump.', head('Practise safely'), steps(['warm up first', 'practise the phases one by one', 'then link them, short run', 'longer approach, count the rhythm'], 160, 225, dy=80, s=48, colors=[Y, BL, GR, OR]), clear=True),
        B('Safety rules: check the take-off board and sand pit are clear, loosen the sand, wear suitable shoes, and wait your turn. Watch each other and give kind feedback on the approach, take-off, flight and landing.', head('Safety and feedback'), steps(['clear and loosen the pit', 'good shoes, wait your turn', 'watch and give feedback', 'rest if you feel pain'], 160, 225, dy=80, s=48, colors=[RD, OR, GR, BL]), clear=True),
    ])
    c = board('Long distance races', [
        B('Long distance races are races of 3 000 metres and more. They test endurance. In athletics they include the 3 000 metre steeplechase, the 5 000 metres, the 10 000 metres, the half marathon and the marathon, which is 42 kilometres.', head('Long distance races'), TBL([['race', 'distance'], ['steeplechase', '3 000 m'], ['5 000 metres', '5 km'], ['10 000 metres', '10 km'], ['half marathon', '21 km'], ['marathon', '42 km']], 270, 170, 360, 52, s=36, cws=[420, 330]), clear=True),
        B('Kenya has gained a lot from long distance running. Athletes from places like Iten and Eldoret win medals at the Olympics and world events. They bring pride, jobs, sponsorships, tourism and money to their families and the country.', head('Benefits to Kenya'), steps(['medals and national pride', 'jobs and income', 'sponsorship, tourism', 'role models for youth'], 220, 225, dy=80, s=50, colors=[Y, GR, BL, OR]), clear=True),
    ])
    d = board('Long distance running technique', [
        B('A good long distance runner has a relaxed start, a steady arm action, even pacing, a smooth stride and controlled breathing. Start in a balanced position, then settle into your pace and do not go too fast too early.', head('Five techniques'), steps(['start: balanced, then settle', 'arm action: relaxed, 90° bend', 'pacing: even effort', 'stride: smooth and light', 'breathing: deep and steady'], 200, 205, dy=62, s=46, colors=[Y, BL, GR, OR, PK]), clear=True),
        B('Hold your head up, shoulders relaxed, and swing your arms back and forward with elbows bent, not across the body. Land lightly under your hips. Breathe in through the nose and mouth in a steady rhythm.', head('Good form'), STICK(300, 330, 110, 12, -35, 60, (-30, -60), (40, 5)), STICK(560, 330, 110, 12, 50, -35, (35, 5), (-30, -60)), W('arms bent, swing back and forward', 930, 270, s=36, c=BL, k='center'), W('light landing', 930, 340, s=36, c=GR, k='center'), W('head up, relaxed', 930, 410, s=36, c=OR, k='center'), GROUND(120, 700, 430), clear=True),
        B('Run with a partner at a pace where you can still talk. Safety: drink water, wear a cap in the sun, and stop if you feel dizzy. Give feedback on pacing, arm swing and breathing.', head('Train safely'), steps(['talk-pace running', 'drink water, shade', 'stop if dizzy', 'feedback on form'], 220, 225, dy=80, s=50, colors=[BL, GR, OR, PK]), clear=True),
    ])
    mo = [PG([(300 + (i % 5) * 70 + (0 if (i // 5) % 2 else 0), 180 + (i // 5) * 62), (360 + (i % 5) * 70, 180 + (i // 5) * 62), (360 + (i % 5) * 70, 232 + (i // 5) * 62), (300 + (i % 5) * 70, 232 + (i // 5) * 62)], WH, fill=['#d62828', '#f7b500', '#2a8fe0', '#2eab4f', '#7b2cbf'][(i * 2 + i // 5) % 5]) for i in range(20)]
    e = board('Characteristics of mosaic', [
        B('A mosaic is a picture made of many small pieces fixed onto a surface called the support. The pieces can be paper, bottle tops, tiles, seeds or stones. A mosaic usually uses one kind of material, called mono media.', head('What is a mosaic?'), *mo, W('small pieces', 800, 230, s=44, c=BL, k='center'), W('on a support', 800, 310, s=44, c=GR, k='center'), W('one kind of material', 800, 390, s=40, c=Y, k='center'), clear=True),
        B('Look for three things. The pieces are the same kind of material. They are spaced evenly with small gaps, so the support shows between them. The colour of the pieces contrasts with the colour of the support.', head('Look for these'), steps(['mono media: one material', 'even spacing between pieces', 'colour contrast: pieces vs support'], 160, 240, dy=95, s=48, colors=[BL, GR, OR]), clear=True),
    ])
    f = board('Making a mosaic', [
        B('Plan a mosaic on the theme of athletics. Collect materials such as coloured paper, bottle tops or seeds, a support like cardboard, an adhesive and a pair of safe scissors. Sketch the picture on the support, for example a runner.', head('Plan and collect'), steps(['theme: athletics', 'collect pieces, support, glue', 'sketch the picture on the support'], 160, 240, dy=95, s=50, colors=[Y, BL, GR]), clear=True),
        B('Stick the pieces onto the sketch with an adhesive, working in small areas. Keep the pieces evenly spaced, and use light pieces on a dark support so they contrast. Work as a team: each person fills one part.', head('Stick the pieces'), steps(['glue small areas at a time', 'even gaps between pieces', 'contrast: light on dark', 'team work: one part each'], 200, 225, dy=80, s=48, colors=[BL, GR, OR, PK]), clear=True),
        B('A mosaic can also improve the environment. Use waste such as bottle tops and old magazines to make a mosaic, and display it at school. This reduces waste and makes the place more attractive.', head('Mosaic and the environment'), steps(['reuse waste materials', 'less litter', 'beautiful surroundings'], 200, 240, dy=95, s=54, colors=[GR, BL, OR]), clear=True),
    ])
    g = board('Acknowledging efforts', [
        B('Display your mosaic and talk about it. Say what you like in your own and others work. When you watch athletes, praise their effort and encourage them. Everyone improves with practice and kind words.', head('Praise effort'), steps(['display and talk about work', 'praise effort, not only winning', 'encourage each other'], 200, 240, dy=95, s=52, colors=[BL, GR, OR]), clear=True),
    ])
    return {'t1': [a], 't2': [b], 't3': [c], 't4': [d], 't5': [e], 't6': [f], 't7': [g]}

def practice():
    return {'t1': [ORDER('Put the phases of the triple jump in order', ['Approach run', 'Hop', 'Step', 'Jump', 'Landing']),
                   MATCH('Match each phase to what happens', [('Hop', 'Take off and land on the same foot'), ('Step', 'Land on the other foot'), ('Jump', 'Fly forward and land on both feet'), ('Approach', 'The run-up to the board')])],
            't2': [SCEN('Safe practice', 'Before a triple jump practice you notice the sand in the pit is hard and has stones. What should you do?', ('Loosen the sand and remove the stones first', 'Correct! A safe landing area prevents injury.'), [('Jump anyway to save time', 'A hard landing can injure you.'), ('Let the youngest try first', 'Make the pit safe before anyone jumps.')]),
                   ACT('Triple jump practice', 'Practise the triple jump safely.', ['Warm up with jogging and stretching.', 'Practise hop, step and jump on a mat, one by one.', 'Link them with a short run, then a longer approach.', 'Give your partner feedback on the take-off and landing.'], 'Loosen the sand, check the area and wear shoes.')],
            't3': [MATCH('Match each race to its distance', [('Marathon', '42 km'), ('Half marathon', '21 km'), ('10 000 metres', '10 km'), ('5 000 metres', '5 km')]),
                   SORT('Is it a benefit of long distance running to Kenya?', [('y', 'Benefit'), ('n', 'Not a benefit')], [('Medals and national pride', 'y'), ('Jobs and sponsorship', 'y'), ('Role models for youth', 'y'), ('Makes roads longer', 'n')])],
            't4': [SORT('Is it good long distance technique?', [('g', 'Good technique'), ('b', 'Poor technique')], [('Even pacing', 'g'), ('Relaxed arms bent', 'g'), ('Deep, steady breathing', 'g'), ('Sprinting at the start', 'b'), ('Arms swinging across the body', 'b'), ('Heavy stamping stride', 'b')]),
                   ACT('Talk-pace run', 'Practise long distance technique.', ['Warm up and drink some water.', 'Run at a pace where you can still talk, with a partner.', 'Check each other\'s arm action, stride and breathing.', 'Cool down and stretch.'], 'Wear a cap in the sun and stop if you feel dizzy.')],
            't5': [SORT('Is the statement true of a mosaic?', [('y', 'True'), ('n', 'False')], [('Made of many small pieces', 'y'), ('Pieces are stuck on a support', 'y'), ('Pieces are spaced evenly', 'y'), ('Pieces touch with no gaps ever', 'n'), ('It is always painted with a brush', 'n')]),
                   MATCH('Match each word to its meaning', [('Support', 'The surface the pieces are stuck on'), ('Adhesive', 'Glue that holds the pieces'), ('Spacing', 'The even gaps between pieces'), ('Mono media', 'Pieces all of one kind of material')])],
            't6': [ORDER('Put the steps of making a mosaic in order', ['Choose the theme: athletics', 'Collect pieces, support and adhesive', 'Sketch the picture on the support', 'Stick the pieces with even gaps', 'Display the mosaic']),
                   ACT('Athletics mosaic', 'Make a group mosaic of an athlete.', ['Choose a Kenyan athlete or an athletics event.', 'Collect waste pieces such as bottle tops or coloured paper.', 'Sketch the picture, then stick pieces with even gaps and good contrast.'], 'Use safe scissors and keep glue away from eyes and mouth.')],
            't7': [SCEN('A slow finisher', 'A classmate finishes last in the run but keeps going. What is the best thing to do?', ('Cheer and praise the effort', 'Correct! Acknowledging effort encourages everyone.'), [('Laugh at the slow time', 'That is unkind.'), ('Ignore the runner', 'Encouragement matters.')])]}

def revision():
    RV, EX = {}, {}
    RV['t1'] = [Q('What are the phases of the triple jump, and why must we follow them?', DIA('flow', 'Triple jump phases', steps=['Approach run', 'Hop: same foot to same foot', 'Step: land on the other foot', 'Jump: land on both feet', 'Landing in the sand pit'], col='b'), UL('Following the phases keeps <b>speed and balance</b>, gives a <b>longer jump</b> and prevents <b>injury</b>.'), kiq=True)]
    EX['t1'] = [('Name the three jumps of the triple jump in order. (3 marks)', 'Hop, step, jump.')]
    RV['t2'] = [Q('How do we perform the triple jump safely?', OL('Warm up.', 'Practise each phase on a mat or soft ground.', 'Link the phases with a short, then a longer run.', 'Check the pit is loose and clear, wear shoes, wait your turn.', 'Give and take feedback.'))]
    EX['t2'] = [('State two safety rules in triple jump. (2 marks)', 'Loosen and clear the sand pit; wait your turn.')]
    RV['t3'] = [Q('Which are the long distance races, and how has long distance running benefited Kenya?', TB(['Race', 'Distance'], ['Steeplechase', '3 000 m'], ['5 000 metres', '5 km'], ['10 000 metres', '10 km'], ['Half marathon', '21 km'], ['Marathon', '42 km']), UL('Medals and <b>national pride</b>; <b>jobs</b>, sponsorship and tourism; <b>role models</b> for the youth.'), kiq=True)]
    EX['t3'] = [('Name two long distance races. (2 marks)', 'Marathon and 10 000 metres.'), ('State two ways long distance running has benefited Kenya. (2 marks)', 'Medals and pride; income and jobs.')]
    RV['t4'] = [Q('What techniques do we use in long distance running?', TB(['Technique', 'What to do'], ['Start', 'Balanced, then settle into pace'], ['Arm action', 'Relaxed, elbows bent, swing back and forward'], ['Pacing', 'Spread effort evenly'], ['Stride', 'Smooth and light'], ['Breathing', 'Deep and steady']))]
    EX['t4'] = [('Describe good arm action in distance running. (2 marks)', 'Elbows bent and relaxed, swinging back and forward, not across the body.')]
    RV['t5'] = [Q('What are the characteristics of a mosaic?', UL('Made of many <b>small pieces</b> fixed on a <b>support</b> with <b>adhesive</b>.', '<b>Mono media</b>: pieces are one kind of material.', '<b>Even spacing</b> between pieces.', '<b>Colour contrast</b> between the pieces and the support.'))]
    EX['t5'] = [('Define a mosaic. (2 marks)', 'A picture made of many small pieces stuck onto a surface.')]
    RV['t6'] = [Q('How can a mosaic be made and used to improve the environment?', OL('Choose a theme and sketch it on the support.', 'Collect pieces and adhesive.', 'Stick pieces with even gaps and contrast.', 'Display and talk about it.'), UL('Use <b>waste materials</b> such as bottle tops: this cuts litter and <b>beautifies</b> the surroundings.'), kiq=True)]
    EX['t6'] = [('Explain how a mosaic can help the environment. (2 marks)', 'It reuses waste and makes places attractive.')]
    RV['t7'] = [Q('How do we acknowledge efforts in athletics and mosaic?', UL('<b>Praise effort</b>, not only winning.', 'Display work and give <b>kind feedback</b>.', '<b>Encourage</b> others to keep trying.'))]
    EX['t7'] = [('Why should we praise the effort of others? (1 mark)', 'It encourages them to improve.')]
    return RV, EX

def quiz():
    T = [o[1] for o in OUT]; Q_ = {}
    Q_['t1'] = [mcq(T[0], 'The triple jump phases after the approach are:', 'Hop, step, jump', ['Jump, step, hop', 'Skip, run, jump', 'Hop, hop, hop']), mcq(T[0], 'In the hop you land on:', 'The same foot', ['The other foot', 'Both feet', 'Your hands']), mcq(T[0], 'The jump ends with a landing in:', 'The sand pit', ['The grass', 'The track', 'The water']), tf(T[0], 'Following the phases helps prevent injury.', True)]
    Q_['t2'] = [mcq(T[1], 'Before triple jumping we should:', 'Warm up and loosen the sand', ['Skip the warm-up', 'Wear no shoes', 'Run on a wet floor']), tf(T[1], 'We practise the phases one by one before linking them.', True), tf(T[1], 'We should wait our turn.', True)]
    Q_['t3'] = [mcq(T[2], 'The marathon is about:', '42 km', ['10 km', '5 km', '100 km']), mcq(T[2], 'Which is a long distance race?', '10 000 metres', ['100 metres', '200 metres', 'Long jump']), mcq(T[2], 'Long distance running has given Kenya:', 'Medals and pride', ['Only noise', 'No benefit', 'Fewer athletes']), tf(T[2], 'Long distance running tests endurance.', True)]
    Q_['t4'] = [mcq(T[3], 'Good pacing means:', 'Spreading effort evenly', ['Sprinting at the start', 'Stopping often', 'Running backwards']), mcq(T[3], 'Good breathing in distance running is:', 'Deep and steady', ['Holding the breath', 'Very fast and shallow', 'Only through the ears']), mcq(T[3], 'Arms should be:', 'Relaxed with elbows bent', ['Stiff and straight', 'Crossed in front', 'Raised above the head']), tf(T[3], 'We should drink water when training.', True)]
    Q_['t5'] = [mcq(T[4], 'A mosaic is made from:', 'Many small pieces', ['One large block', 'Only paint', 'A photograph']), mcq(T[4], 'The surface a mosaic is stuck on is the:', 'Support', ['Frame', 'Adhesive', 'Piece']), mcq(T[4], 'Mono media means pieces are:', 'One kind of material', ['Every material', 'Paint', 'Photographs']), tf(T[4], 'Mosaic pieces are spaced evenly.', True)]
    Q_['t6'] = [mcq(T[5], 'First in making a mosaic we:', 'Choose a theme and sketch', ['Display it', 'Throw away materials', 'Use all the glue']), mcq(T[5], 'Which waste can be used for a mosaic?', 'Bottle tops', ['Broken glass', 'Chemicals', 'Hot ashes']), tf(T[5], 'Mosaics made from waste can improve the environment.', True)]
    Q_['t7'] = [mcq(T[6], 'We should acknowledge others by:', 'Praising their effort', ['Mocking them', 'Ignoring them', 'Taking their work']), tf(T[6], 'Encouragement helps people improve.', True)]
    return Q_

def module():
    NT, PR, (RV, EX), QZ = notes(), practice(), revision(), quiz()
    import artsx
    O2, NT, PR, RV, EX, QZ = combine(OUT, NT, PR, RV, EX, QZ, artsx.exts(ID, len(OUT)))
    return assemble(ID, TITLE, KIQ, O2, GLOSS, NT, PR, RV, EX, QZ, [('Three connected jumps', 'triple jump'), ('Running races of 3 000 m and more', 'long distance'), ('A picture of many small pieces', 'mosaic'), ('The surface a mosaic is stuck on', 'support'), ('Spreading effort evenly', 'pacing')], hero='amani')
