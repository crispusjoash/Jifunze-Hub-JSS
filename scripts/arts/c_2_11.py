"""Grade 9 Creative Arts and Sports 2.11 Swimming (optional) (KICD design: 10 lessons)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from artmod import *

ID, TITLE = '2-11', 'Swimming (optional)'
KIQ = ['How can swimming skills be performed safely?', 'Why is synchrony important in the butterfly stroke?']
OUT = [('a', 'Describe the body position in the standing dive and the butterfly stroke'), ('b', 'Perform a standing dive'), ('c', 'Perform the butterfly stroke'), ('d', 'Appreciate swimming as a life skill')]
GLOSS = [('Standing dive', 'A dive made from a standing position at the edge of a pool, entering the water head first.'), ('Streamlined', 'A long, narrow body shape that moves easily through the water.'), ('Butterfly stroke', 'A stroke in which both arms move together over the water while the legs do a dolphin kick.'), ('Dolphin kick', 'A kick in which both legs move together up and down, like a dolphin\'s tail.'),
         ('Synchrony', 'Moving different parts of the body together at the right time.'), ('Recovery', 'The part of an arm stroke when the arms swing forward over the water.'), ('Life skill', 'A skill that helps a person stay safe and well in daily life.'), ('Lifeguard', 'A trained person who watches swimmers and helps in an emergency.')]

def water(y=380):
    return [LN((60, y), (1220, y), BL, width=4, ctrl=(640, y - 14)), W('water', 1170, y + 40, s=34, c=BL, k='center')]

def notes():
    a = board('Body positions', [
        B('Swimming is a life skill and a sport. Before any swimming, follow the safety rules: swim only with a trained adult or lifeguard present, never alone, know the depth of the water, and do not run on the pool side.', head('Safety first'), steps(['swim with an adult or lifeguard', 'never alone', 'know the depth of the water', 'no running on the pool side'], 200, 225, dy=80, s=48, colors=[RD, OR, BL, GR]), clear=True),
        B('The standing dive starts at the pool edge. Feet are together and the toes curl over the edge. The knees are slightly bent, the arms are stretched forward or swung back, and the head is up looking at the water ahead.', head('Standing dive: ready'), STICK(420, 330, 110, 12, -140, 140, (-8, -8), (8, 8)), PG([(60, 440), (480, 440), (480, 465), (60, 465)], WH, fill='#c9d7e0'), *water(440), W('toes curl over the edge', 760, 260, s=36, c=Y, k='center'), clear=True),
        B('In the butterfly stroke the body is flat and stretched out in the water, face down. Both arms work together at the same time. The legs also move together in a dolphin kick, and the body undulates like a wave.', head('Butterfly body position'), LN((150, 300), (1050, 300), WH, width=7, ctrl=(600, 240)), CI(180, 290, 26, WH), LN((300, 300), (350, 340), BL, width=5), LN((880, 300), (1050, 360), OR, width=5), W('flat, face down', 640, 200, s=40, c=Y, k='center'), W('wave-like body movement', 640, 440, s=38, c=GR, k='center'), clear=True),
    ])
    b = board('The standing dive', [
        B('Phase one: stand ready with toes curled over the edge. Bend your knees, and swing your arms back, and then forward and up, together. Phase two: push off the edge with your legs and fly out, arms stretched overhead and hands together.', head('Push and fly'), steps(['ready: toes over the edge', 'knees bend, arms swing', 'push off, arms overhead', 'hands together, head between arms'], 200, 225, dy=80, s=46, colors=[BL, GR, OR, Y]), clear=True),
        B('Phase three: enter the water hands first, arms by your ears, body straight, toes pointed. Phase four: glide, then tilt your hands up to rise to the surface. Keep your head tucked between your arms to protect it.', head('Enter and glide'), steps(['enter hands first, body straight', 'toes pointed, head tucked', 'glide under the surface', 'tilt hands up to surface'], 200, 225, dy=80, s=46, colors=[BL, GR, OR, Y]), clear=True),
        B('Dive only into deep water that is clear and at least as deep as your teacher says, never into shallow or unknown water, and never when someone is in the way. Always practise with a teacher or lifeguard and follow the rules.', head('Dive safely'), steps(['deep, clear water only', 'check no one is in the way', 'teacher or lifeguard present', 'never dive in unknown water'], 200, 225, dy=80, s=46, colors=[RD, OR, GR, BL]), clear=True),
    ])
    c = board('The butterfly stroke', [
        B('The butterfly stroke has an arm action and a leg action. Both hands enter the water together in front, shoulder-width apart. They pull back under the body, push past the hips, then swing forward over the water. That swing is the recovery.', head('Arm action'), steps(['enter together, shoulder width', 'pull back under the body', 'push past the hips', 'recovery: swing forward over the water'], 200, 225, dy=80, s=46, colors=[BL, GR, OR, Y]), clear=True),
        B('For the legs, the dolphin kick moves both legs together, up and down, with the knees slightly bent. There are two kicks in each arm stroke: one as the hands enter the water, and one as the hands push past the hips.', head('Leg action'), steps(['both legs together', 'up and down, like a dolphin', 'two kicks per arm stroke', '1st kick: hands enter; 2nd: hands exit'], 200, 225, dy=80, s=44, colors=[BL, GR, OR, Y]), clear=True),
        B('Breathing: lift your head forward at the end of the arm pull to breathe, and put your face down again as the arms swing forward. You can breathe every stroke or every second stroke. Do not lift your head too high or you will lose the rhythm.', head('Breathing'), steps(['head up at the end of the pull', 'face down as arms recover', 'every one or two strokes', 'do not lift too high'], 200, 225, dy=80, s=46, colors=[BL, GR, OR, Y]), clear=True),
        B('Synchrony means that arms, legs, body and breathing work together at the right times. In butterfly it is very important: if the kicks and arm pulls are not timed together, the swimmer tires quickly, loses speed and rhythm and can swallow water.', head('Why synchrony?'), steps(['arms, legs, body together', 'correct timing saves energy', 'smooth, strong, fast', 'safe breathing'], 200, 225, dy=80, s=46, colors=[Y, BL, GR, OR]), clear=True),
        B('Practise step by step: first the kick on its own holding a board, then one arm, then both arms with the kick, and last the breathing. Combine the standing dive with a few strokes of butterfly, always with a lifeguard or teacher.', head('Practise step by step'), steps(['kick with a board', 'one arm, then both arms', 'add breathing', 'dive, then butterfly'], 200, 225, dy=80, s=46, colors=[BL, GR, OR, Y]), clear=True),
    ])
    d = board('Swimming as a life skill', [
        B('Swimming is a life skill because it can save your life and the lives of others, for example when a boat capsizes or someone falls into a river. It also keeps the body fit, strengthens muscles and is enjoyable.', head('Why swim?'), steps(['saves lives', 'keeps the body fit', 'enjoyable and relaxing', 'jobs: coach, lifeguard'], 200, 225, dy=80, s=48, colors=[RD, GR, BL, Y]), clear=True),
        B('Respect water. Learn from a qualified teacher, never swim after a big meal or when sick, and tell an adult before you swim. Appreciate swimmers of all levels, and encourage those who are learning.', head('Respect and encourage'), steps(['learn from a qualified teacher', 'tell an adult before swimming', 'encourage beginners'], 200, 240, dy=95, s=48, colors=[BL, GR, OR]), clear=True),
    ])
    return {'t1': [a], 't2': [b], 't3': [c], 't4': [d]}

def practice():
    return {'t1': [SORT('Is it a safe or unsafe swimming habit?', [('s', 'Safe'), ('u', 'Unsafe')], [('Swim with a lifeguard present', 's'), ('Know the depth of the water', 's'), ('Swim alone in a river', 'u'), ('Run on the pool side', 'u')]),
                   MATCH('Match each part of the standing dive to its description', [('Ready position', 'Toes curled over the edge, knees bent'), ('Flight', 'Push off with arms stretched overhead'), ('Entry', 'Hands first, body straight, toes pointed'), ('Glide', 'Streamlined under the water before surfacing')])],
            't2': [ORDER('Put the phases of a standing dive in order', ['Stand ready with toes over the edge', 'Bend the knees and swing the arms', 'Push off with arms overhead', 'Enter the water hands first', 'Glide and surface']),
                   SCEN('Where to dive?', 'You see a lake and want to dive in, but you do not know how deep it is. What should you do?', ('Not dive: find out the depth and only dive into deep, safe water with an adult', 'Correct! Diving into shallow or unknown water can cause serious injury.'), [('Dive in quickly to check', 'That is very dangerous.'), ('Let a younger child try first', 'Never put others at risk.')]),
                   ACT('Dive practice', 'Practise the standing dive.', ['Warm up on dry land.', 'Practise the ready position and arm swing on the pool side.', 'With the teacher, dive into deep water, hands first.', 'Glide and surface, then give your partner feedback.'], 'Dive only into deep water with a teacher or lifeguard present.')],
            't3': [MATCH('Match each part of the butterfly to what happens', [('Arm entry', 'Both hands enter together at shoulder width'), ('Pull and push', 'Hands press back under the body past the hips'), ('Recovery', 'Arms swing forward over the water'), ('Leg action', 'Dolphin kick, two per arm stroke')]),
                   SCEN('Out of time', 'A swimmer\'s kicks and arms are not timed together, and the swimmer tires quickly. What skill is missing?', ('Synchrony: arms, legs and breathing working together', 'Correct! Synchrony saves energy and keeps the stroke smooth.'), [('Louder splashing', 'Noise does not help.'), ('A longer pool', 'The timing of the stroke is the problem.')]),
                   ACT('Butterfly practice', 'Practise the butterfly stroke in steps.', ['Practise the dolphin kick holding a board.', 'Practise one arm, then both arms.', 'Add the kick and breathing together.', 'Give your partner feedback on timing.'], 'Swim only with a lifeguard or teacher and stay in water you can stand in.')],
            't4': [SCEN('A boat tips over', 'A boat tips over on a lake near where you live. Why is swimming an important life skill?', ('It can help you save yourself and others', 'Correct! Swimming can save lives.'), [('It does not help in emergencies', 'Swimming skills are important in emergencies.'), ('Only lifeguards need it', 'Everyone benefits from learning to swim.')])]}

def revision():
    RV, EX = {}, {}
    RV['t1'] = [Q('What are the body positions in the standing dive and the butterfly stroke?', TB(['Skill', 'Body position'], ['Standing dive: ready', 'Standing at the edge, toes curled over, knees slightly bent, head up'], ['Standing dive: flight and entry', 'Arms stretched overhead, hands together, head tucked between arms, body straight, hands enter first'], ['Butterfly stroke', 'Body flat and face down, both arms move together, legs do a dolphin kick, body moves like a wave']), UL('<b>Safety:</b> swim with a lifeguard or adult, know the depth, never swim alone.'), kiq=True)]
    EX['t1'] = [('Describe the ready position for a standing dive. (3 marks)', 'Feet together, toes over the edge, knees slightly bent, head up.')]
    RV['t2'] = [Q('How do we perform a standing dive?', OL('Stand ready, toes curled over the edge.', 'Bend the knees and swing the arms.', 'Push off with the arms stretched overhead, hands together.', 'Enter hands first, body straight, toes pointed.', 'Glide, then tilt the hands up to surface.'), P('Dive only into <b>deep, clear water</b>, with a teacher or lifeguard present.'))]
    EX['t2'] = [('State two safety rules for diving. (2 marks)', 'Dive only in deep water; have a lifeguard present.')]
    RV['t3'] = [Q('How is the butterfly stroke performed, and why is synchrony important?', TB(['Part', 'What to do'], ['Arms', 'Enter together, pull back, push past the hips, recover over the water'], ['Legs', 'Dolphin kick: two kicks per arm stroke'], ['Breathing', 'Head up at the end of the pull, every one or two strokes']), P('<b>Synchrony</b> means arms, legs, body and breathing working together. It saves energy, keeps the rhythm and makes the stroke smooth and safe.'), kiq=True)]
    EX['t3'] = [('Explain why synchrony is important in butterfly. (2 marks)', 'It saves energy and keeps the stroke smooth and fast.')]
    RV['t4'] = [Q('Why is swimming a life skill?', UL('It can <b>save lives</b>, yours and others.', 'It keeps the body <b>fit</b> and is enjoyable.', 'It can lead to jobs such as <b>coach or lifeguard</b>.'))]
    EX['t4'] = [('Give two reasons why swimming is a life skill. (2 marks)', 'It can save lives; it keeps us fit.')]
    return RV, EX

def quiz():
    T = [o[1] for o in OUT]; Q_ = {}
    Q_['t1'] = [mcq(T[0], 'In a standing dive the toes are:', 'Curled over the edge', ['Far from the edge', 'Pointing up', 'Hidden']), mcq(T[0], 'In butterfly, the arms move:', 'Together', ['One at a time', 'Never', 'Behind the back']), mcq(T[0], 'Which is a safety rule?', 'Swim with a lifeguard present', ['Swim alone', 'Run on the pool side', 'Dive into unknown water']), tf(T[0], 'We should know the depth of the water.', True)]
    Q_['t2'] = [mcq(T[1], 'In a dive we enter the water:', 'Hands first', ['Feet first', 'Back first', 'Stomach first']), mcq(T[1], 'During the dive the head is:', 'Between the arms', ['Up high', 'Looking back', 'Under the legs']), tf(T[1], 'We should dive only into deep, clear water.', True)]
    Q_['t3'] = [mcq(T[2], 'The butterfly leg action is the:', 'Dolphin kick', ['Scissor kick', 'Frog kick', 'Walking']), mcq(T[2], 'How many kicks in each butterfly arm stroke?', 'Two', ['One', 'Five', 'None']), mcq(T[2], 'The recovery is when the arms:', 'Swing forward over the water', ['Pull under the body', 'Rest on the bottom', 'Stop']), mcq(T[2], 'Synchrony means:', 'Body parts working together', ['Swimming alone', 'Stopping', 'Splashing']), tf(T[2], 'Good timing saves energy in butterfly.', True)]
    Q_['t4'] = [mcq(T[3], 'Swimming can help to:', 'Save lives', ['Cause accidents', 'Avoid exercise', 'Stop us enjoying water']), tf(T[3], 'Swimming keeps the body fit.', True)]
    return Q_

def module():
    NT, PR, (RV, EX), QZ = notes(), practice(), revision(), quiz()
    import artsx
    O2, NT, PR, RV, EX, QZ = combine(OUT, NT, PR, RV, EX, QZ, artsx.exts(ID, len(OUT)))
    return assemble(ID, TITLE, KIQ, O2, GLOSS, NT, PR, RV, EX, QZ, [('A dive from the pool edge', 'standing dive'), ('A stroke with both arms together', 'butterfly'), ('A kick like a dolphin tail', 'dolphin kick'), ('Body parts moving together at the right time', 'synchrony')], hero='amani')
